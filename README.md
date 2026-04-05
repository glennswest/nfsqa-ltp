# nfsqa-ltp

Debian packaging for the NFS subset of [Linux Test Project](https://github.com/linux-test-project/ltp).

Focused on NFS locking (multi-process, multi-client), fsx random I/O torture, and NFS stress tests.

## Build

```bash
./build.sh
```

## Usage

```bash
sudo apt install ./nfsqa-ltp_*.deb

mount -t nfs4 <SERVER>:/export /mnt/test

# Lock tests (8 processes)
nfsqa-ltp-locktests -n 8 -f /mnt/test/lockfile

# Lock tests (multi-client, 4 clients)
nfsqa-ltp-locktests -n 8 -f /mnt/test/lockfile -c 4

# fsx random I/O torture
nfsqa-ltp-fsx /mnt/test/fsx-testfile
```
