import argparse
import os

import m5
from m5.objects import (
    AddrRange,
    MemCtrl,
    Process,
    Root,
    SEWorkload,
    SrcClockDomain,
    System,
    SystemXBar,
    VoltageDomain,
)
from m5.objects.DRAMInterface import DDR3_1600_8x8
from m5.objects import TimingSimpleCPU


def make_process(binary, arguments):
    if not os.path.exists(binary):
        raise FileNotFoundError(f"Binary not found: {binary}")
    proc = Process()
    proc.executable = binary
    proc.cmd = [binary] + arguments
    return proc


def build_system(args):
    system = System()

    system.clk_domain = SrcClockDomain()
    system.clk_domain.clock = args.clock
    system.clk_domain.voltage_domain = VoltageDomain()

    system.mem_mode = "timing"
    system.mem_ranges = [AddrRange(args.mem_size)]

    system.cpu = [TimingSimpleCPU() for _ in range(args.num_cores)]

    system.membus = SystemXBar()

    for cpu in system.cpu:
        cpu.createInterruptController()
        cpu.icache_port = system.membus.cpu_side_ports
        cpu.dcache_port = system.membus.cpu_side_ports
        cpu.mmu.connectWalkerPorts(
            system.membus.cpu_side_ports,
            system.membus.cpu_side_ports,
        )
        for intr in cpu.interrupts:
            intr.pio           = system.membus.mem_side_ports
            intr.int_requestor = system.membus.cpu_side_ports
            intr.int_responder = system.membus.mem_side_ports

    system.mem_ctrl = MemCtrl()
    system.mem_ctrl.dram = DDR3_1600_8x8()
    system.mem_ctrl.dram.range = system.mem_ranges[0]
    system.mem_ctrl.port = system.membus.mem_side_ports

    system.system_port = system.membus.cpu_side_ports

    system.workload = SEWorkload.init_compatible(args.binary)

    # Single shared process — pthreads share one address space
    process = make_process(args.binary, args.args)
    for cpu in system.cpu:
        cpu.workload = process
        cpu.createThreads()

    return system


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary",    required=True)
    parser.add_argument("--args",      nargs="*", default=[])
    parser.add_argument("--num-cores", type=int,  default=4)
    parser.add_argument("--clock",     default="2GHz")
    parser.add_argument("--mem-size",  default="512MiB")
    parser.add_argument("--max-ticks", type=int,  default=100000000)

    args = parser.parse_args()

    system = build_system(args)
    root = Root(full_system=False, system=system)
    m5.instantiate()

    print("=== gem5 TLP experiment ===")
    print(f"Binary : {args.binary}")
    print(f"Cores  : {args.num_cores}")
    print(f"Clock  : {args.clock}")

    exit_event = m5.simulate(args.max_ticks) if args.max_ticks > 0 else m5.simulate()
    print(f"Exiting @ tick {m5.curTick()} because {exit_event.getCause()}")


main()