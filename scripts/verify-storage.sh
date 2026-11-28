#!/usr/bin/env bash
# Read-only identity check. It never formats, mounts, or edits fstab.
set -Eeuo pipefail
expected_uuid=${1:-d5002f7b-c806-4914-930f-d006b4cce6e0}
expected_label=${2:-NIGHTFALL_LABS}
device="$(findfs "UUID=$expected_uuid" 2>/dev/null || true)"
[[ -n "$device" ]] || { echo "FAIL: UUID $expected_uuid not found" >&2; exit 1; }
actual_uuid="$(lsblk -dnro UUID "$device")"
actual_label="$(lsblk -dnro LABEL "$device")"
fstype="$(lsblk -dnro FSTYPE "$device")"
mountpoint="$(lsblk -dnro MOUNTPOINTS "$device")"
[[ "$actual_uuid" == "$expected_uuid" ]] || { echo "FAIL: UUID mismatch" >&2; exit 1; }
[[ "$actual_label" == "$expected_label" ]] || { echo "FAIL: label mismatch ($actual_label)" >&2; exit 1; }
printf 'OK device=%s uuid=%s label=%s fstype=%s mount=%s\n' "$device" "$actual_uuid" "$actual_label" "$fstype" "${mountpoint:-unmounted}"

