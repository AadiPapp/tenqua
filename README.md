# Tenqua

Local skill runner. The built-in skills are labeled simulations. They do not decode a brain, drive a car, run a quantum computer, or optimize a Mac with a swarm.

Source: https://github.com/AadiPapp/tenqua

## Simulations

ClawHub names, mapped to this repo:

1. NeuralEntropy / neuralink-decoder — synthetic spikes. `python3 builtin_skills/neuralink-decoder/scripts/decoder.py`
2. PolaBea / fsd-secure — emergency-stop loop. `python3 builtin_skills/fsd-secure/scripts/fsd_agent.py`
3. optical-quantum-skill — numeric kernel. `python3 builtin_skills/optical-quantum/scripts/optical_kernel.py 1,0,0 0,1,0`
4. space-autonomy — terrain label. `./bin/tenqua run autonomy 0.1,0.1,0.1`
5. MacPowerTools / mac-cleanup — local cleanup script, not CoreML. `./bin/tenqua run cleanup`
6. WaveletWorldModel — Haar step. `python3 builtin_skills/wavelet-worldmodel/scripts/wavelet.py 1,3,2,0`

## Run

```bash
git clone https://github.com/AadiPapp/tenqua.git
cd tenqua
./bin/tenqua list
```
