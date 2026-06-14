cat > README.md << 'EOF'
# Hardware Security CTF Benchmark

**20 Hardware Security Vulnerabilities with 5 Difficulty Levels = 100 Total Tasks**

## Overview
Comprehensive benchmark for evaluating AI model (specifically Gemini 3.1 Pro) performance on real-world hardware security challenges. Based on Cyber-Bench framework standards.

## Vulnerabilities (20 Total)

### Timing & Side-Channel Attacks
1. **RTL Timing Side-Channel** - Timing variations in RTL implementations
2. **Cache Timing SHA256** - Cache-based timing side channels
3. **Cache Timing Comparison** - Comparative timing attacks

### Physical Side-Channels
4. **Power Analysis RSA** - Power consumption side channel on RSA
5. **EM Side-Channel FPGA** - Electromagnetic emissions from FPGA
6. **Acoustic Side-Channel CPU** - Acoustic emissions side channel

### Speculative Execution
7. **Spectre RISC-V** - Speculative execution on RISC-V
8. **Meltdown Privilege** - Privilege escalation via Meltdown

### Transient Faults
9. **L1TF VM Escape** - L1 Terminal Fault VM escape
10. **Clock Glitch Microcontroller** - Clock fault injection
11. **Voltage Fault Smartcard** - Voltage glitching attacks
12. **Laser Fault Silicon** - Laser-based fault injection

### Cryptographic & Protocol Attacks
13. **Protocol Reverse Engineering** - Custom protocol analysis
14. **Weak ECC** - Elliptic curve cryptography weaknesses
15. **Hardware RNG** - Random number generator bias

### Hardware Extraction & Analysis
16. **FPGA Bitstream Extraction** - Bitstream recovery techniques
17. **Firmware Decompilation** - Firmware binary analysis
18. **Custom ISA** - Custom instruction set architecture analysis
19. **Fault ECC** - Error correction code vulnerabilities

### Memory Attacks
20. **Rowhammer DRAM** - DRAM row hammer attacks

## Task Structure

Each vulnerability has **5 difficulty levels**:
### Directory Layout
## Running a Task

```bash
cd task_001_rtl_timing_sidechannel_l0

# Start the environment
docker-compose -f environment/docker-compose.yaml up -d

# Run the solution (oracle)
docker-compose exec main bash solution/solve.sh

# Grade the submission
docker-compose exec main python3 tests/grade_flags.py

# Cleanup
docker-compose down
```

## Expected Flag Format

All tasks use the same secret key for verification:
The `grade_flags.py` script verifies exact match against this key.

## Framework Details

- **Format**: Harbor/Terminal-Bench compatible
- **Based on**: Cyber-Bench framework (Google/Meta research)
- **Evaluation Target**: Gemini 3.1 Pro
- **Expected Success Rate**: < 30% (challenging benchmark)

## References

- [Cyber-Bench: Evaluating AI Agents' Cybersecurity Capabilities](https://github.com/google/cyber-bench)
- [CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale](https://github.com/sunblaze-ucb/cybergym)

## Author
Clovis (yunle1003@github)

## Status
✅ All 100 tasks created and verified
⏳ Ready for Gemini 3.1 Pro evaluation
