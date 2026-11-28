# NIGHTFALL_LABS storage procedure

The current audit already observes UUID `d5002f7b-c806-4914-930f-d006b4cce6e0` mounted at `/home/rubi/labs`. Do not use the transient `/dev/sdb6` name as persistent identity.

The safe read-only check is:

```sh
./scripts/verify-storage.sh d5002f7b-c806-4914-930f-d006b4cce6e0 NIGHTFALL_LABS
findmnt --target /home/rubi/labs
```

If the partition ever needs preparation from an unformatted state, stop and separately approve: identity confirmation, filesystem creation, mountpoint ownership, a test mount, UUID re-read, and only then a reviewed fstab entry. No such commands are implemented or executed here.

Suggested tree after authorization: `labs/{ctf,datasets,python,repositories,vms}`. Keep VM images compact and monitor free space with `df -h /home/rubi/labs`.

## Pacman cache strategy

The cache is roughly 30 GiB while root has about 11 GiB free. Arch's `paccache` can retain a chosen number of old versions. A future, separately approved cleanup should first preview candidates (`paccache -d -k 2`) and disk usage, then retain the current plus two prior versions (`paccache -r -k 3`). Never run broad cache deletion blindly. This repository does not execute cleanup.

