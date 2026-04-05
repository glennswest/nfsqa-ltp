#!/bin/bash
set -euo pipefail

UPSTREAM_REPO="https://github.com/linux-test-project/ltp.git"
UPSTREAM_REF="master"
PKG_NAME="nfsqa-ltp"
BUILD_DIR="$(mktemp -d)"

echo "==> Cloning LTP upstream (shallow)..."
git clone --depth 1 --branch "$UPSTREAM_REF" "$UPSTREAM_REPO" "$BUILD_DIR/$PKG_NAME"

echo "==> Copying debian packaging..."
cp -a debian "$BUILD_DIR/$PKG_NAME/"
cp bin/nfsqa-ltp-locktests "$BUILD_DIR/"
cp bin/nfsqa-ltp-fsx "$BUILD_DIR/"

echo "==> Building .deb..."
cd "$BUILD_DIR/$PKG_NAME"
dpkg-buildpackage -us -uc -b

echo "==> Copying .deb to output..."
cp "$BUILD_DIR"/${PKG_NAME}_*.deb "$(dirname "$0")/"

echo "==> Cleaning up..."
rm -rf "$BUILD_DIR"

echo "==> Done. Package:"
ls -la "$(dirname "$0")"/${PKG_NAME}_*.deb
