# Installs one GitHub Actions runner as a systemd service. `project runner --host` sends this file to
# bash on the target machine with the settings in front, so the token never shows in a command line.
main() {
  set -euo pipefail
  fail() { echo "runner setup: $*" >&2; exit 1; }
  local user=github-runner home=/opt/github-runner arch sum dir sudo=""
  dir=$home/$RUNNER_NAME

  # Everything is checked before anything changes.
  [[ $(uname -s) == Linux && -d /run/systemd/system ]] || fail "needs Linux with systemd"
  case $(uname -m) in
    x86_64) arch=x64 sum=$SHA_X64 ;;
    aarch64 | arm64) arch=arm64 sum=$SHA_ARM64 ;;
    *) fail "unsupported processor $(uname -m)" ;;
  esac
  for tool in curl tar git python3 sha256sum runuser useradd; do
    command -v "$tool" >/dev/null || fail "install $tool first"
  done
  if [[ $NEEDS_DOCKER == 1 ]]; then
    command -v docker >/dev/null || fail "the test services need Docker; install it first"
  fi
  if [[ $(id -u) != 0 ]]; then
    sudo=sudo
    if [[ $REMOTE == 1 ]]; then
      sudo -n true 2>/dev/null || fail "sudo asks for a password here. Connect as root, or run the command on this machine with --host this"
    else
      sudo true || fail "needs sudo"
    fi
  fi
  if $sudo test -e "$dir"; then
    fail "$dir already exists. Check its service, or remove that runner first (see .agents/README.md)"
  fi

  file=$(mktemp)  # not local: the trap runs after main returns
  trap 'rm -f "$file"' EXIT
  echo "Downloading runner $VERSION for $arch"
  curl -fsSL -o "$file" "https://github.com/actions/runner/releases/download/v$VERSION/actions-runner-linux-$arch-$VERSION.tar.gz"
  echo "$sum  $file" | sha256sum -c --quiet - || fail "the download doesn't match GitHub's checksum"

  # Its own account, so jobs can't read the files of the person who installed it.
  id "$user" >/dev/null 2>&1 || $sudo useradd --system --create-home --home-dir "$home" --shell /bin/bash "$user"
  if [[ $NEEDS_DOCKER == 1 ]]; then $sudo usermod -aG docker "$user"; fi
  $sudo mkdir -p "$dir"
  $sudo tar xzf "$file" -C "$dir"
  $sudo chown -R "$user:" "$dir"
  $sudo "$dir/bin/installdependencies.sh" >/dev/null </dev/null || fail "could not install the runner's system packages"

  # The token goes in on standard input and on through the environment.
  if ! printf '%s\n' "$TOKEN" | $sudo runuser -u "$user" -- env HOME="$home" bash -c '
    cd "$1" && IFS= read -r ACTIONS_RUNNER_INPUT_TOKEN && export ACTIONS_RUNNER_INPUT_TOKEN &&
    ./config.sh --unattended --url "$2" --name "$3" --labels "$4" </dev/null' _ "$dir" "$URL" "$RUNNER_NAME" "$LABEL"
  then
    $sudo rm -rf "$dir"
    fail "GitHub did not accept the runner; its folder is removed again"
  fi
  $sudo bash -c 'cd "$1" && ./svc.sh install "$2" && ./svc.sh start' _ "$dir" "$user" >/dev/null </dev/null ||
    fail "registered, but the service did not start. Look in $dir"
  echo "Installed in $dir"
}
main
