# Assignment 6

## Docker commands to build X86 binary
```bash
docker build --platform=linux/amd64 -t daxpy-x86 .
```
```bash
docker create --name temp_container daxpy-x86
```
```bash
mkdir -p workloads/bin
```
```bash
docker cp temp_container:/app/daxpy bin/daxpy
```
```bash
docker rm temp_container
```

## Build commands for different configurations

```bash
scons build/X86/gem5.opt -j4
```

```bash
./build/X86/gem5.opt configs/my_configs/run_tlp.py \
  --binary workloads/bin/daxpy \
  --num-cores 4 \
  --max-ticks 100000000
```

- NOTE: The commands should run for every combination of opLat and issueLat values

## Commands to copy stats file to results directory
```bash
mkdir -p results && cp m5out/stats.txt results/i1o6.txt
```
```bash
mkdir -p results && cp m5out/stats.txt results/i2o5.txt
```
```bash
mkdir -p results && cp m5out/stats.txt results/i3o4.txt
```
```bash
mkdir -p results && cp m5out/stats.txt results/i4o3.txt
```
```bash
mkdir -p results && cp m5out/stats.txt results/i5o2.txt
```
```bash
mkdir -p results && cp m5out/stats.txt results/i6o1.txt
```
- NOTE: i1o6 means issuLat=1 and opLat=6. Run the above commands for corresponding configurations