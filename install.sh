#!/bin/sh
# Run from the tagged storefront checkout, or download and inspect this script first.
set -eu
tag=v6.1.183
base="https://github.com/Gald3r-Labs/gald3r/releases/download/$tag"
case "$(uname -s)/$(uname -m)" in
  Darwin/arm64) suffix=darwin-arm64.pkg ;;
  Linux/x86_64) suffix=linux-amd64.tar.gz ;;
  *) echo "Available for Apple Silicon macOS or x86-64 Linux." >&2; exit 1 ;;
esac
name="gald3r-${tag#v}-$suffix"
tmp=$(mktemp -d)
stage=''
cleanup() {
  rm -rf "$tmp"
  if [ -n "$stage" ]; then rm -rf "$stage"; fi
}
trap cleanup EXIT
fetch() { curl --fail --show-error --silent --location --proto '=https' --proto-redir '=https' "$base/$1" -o "$tmp/$1"; }
fetch SHA256SUMS
fetch "$name"
wanted=$(awk -v name="$name" '$2 == name && NF == 2 { count++; hash=$1 } END { if(count != 1) exit 1; print hash }' "$tmp/SHA256SUMS")
case "$suffix" in
  *.pkg) actual=$(shasum -a 256 "$tmp/$name") ;;
  *) actual=$(sha256sum "$tmp/$name") ;;
esac
[ "$wanted" = "${actual%% *}" ] || { echo "SHA-256 verification failed" >&2; exit 1; }
if [ "$suffix" = darwin-arm64.pkg ]; then
  spctl --assess --type install "$tmp/$name"
  sudo /usr/sbin/installer -pkg "$tmp/$name" -target /
else
  root="${XDG_DATA_HOME:-$HOME/.local/share}/gald3r"
  folder="${name%.tar.gz}"
  mkdir -p "$root"
  stage=$(mktemp -d "$root/.stage.XXXXXXXX")
  tar -xzf "$tmp/$name" -C "$stage"
  test -x "$stage/$folder/gald3r"
  mv -nT "$stage/$folder" "$root/$folder"
  test ! -e "$stage/$folder" || { echo "Installation already exists at $root/$folder" >&2; exit 1; }
  printf 'Installed in %s\nAdd this directory to PATH and open a new shell.\n' "$root/$folder"
fi
