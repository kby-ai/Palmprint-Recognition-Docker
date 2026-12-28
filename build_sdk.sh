#!/bin/bash
# Rebuild the SDK files in this folder from the palm-c source project.
#   ./build_sdk.sh [path/to/palm-c]
# Run it on Ubuntu 24.04 or 22.04. The image uses 24.04, and a library built on
# a newer system would not load there.
set -e
cd "$(dirname "$0")"
source_dir=${1:-../palm-c}
build_dir=$(mktemp -d)
trap 'rm -rf "$build_dir"' EXIT

# $ORIGIN: load the other libraries from the folder of libpalmsdk.so.
# CRYPTO11_LIBRARY=OFF: always build the OpenSSL adapter, the image needs it.
cmake -S "$source_dir" -B "$build_dir" \
    -DCMAKE_BUILD_WITH_INSTALL_RPATH=ON -DCMAKE_INSTALL_RPATH='$ORIGIN' \
    -DCRYPTO11_LIBRARY=OFF
cmake --build "$build_dir" --target palmsdk -j"$(nproc)"

cp "$build_dir/libpalmsdk.so" "$build_dir/libcrypto.so.1.1" .
cp "$source_dir/cryptolens/lib/libimutils.so" .
strip --strip-unneeded libpalmsdk.so libcrypto.so.1.1
mkdir -p models
cp "$source_dir/models/model1.bin" "$source_dir/models/model2.bin" models/
echo "SDK files updated"
