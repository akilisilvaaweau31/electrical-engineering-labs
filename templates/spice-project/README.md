# [SPICE experiment name]

**Question:** [What behavior does the simulation investigate?]

**State:** Template. Record each new experiment separately. Physical measurements pending.

## Source of truth

Save the editable schematic or netlist. If both are present, identify which is authoritative and how the other was generated. Store a README with the assumptions and the simulator version used.

For LTspice work, place the project in an appropriately named subfolder under the existing `ltspice/` directory. Keep large generated raw outputs outside ordinary Git history unless there is a specific reason to retain them.

## Before running

- Predict the response and calculate one reference value.
- Confirm component values, units, ground, sources, and node labels.
- Identify model origins and any redistribution restrictions.
- Choose analysis settings that resolve the behavior of interest.

## Run record

| Setting | Actual value |
| --- | --- |
| Simulator/version | Not recorded |
| Source file/commit | Not recorded |
| Exact command and log path | Not recorded |
| Analysis | Not run |
| Time span and maximum step, if transient | Not recorded |
| Initial conditions | Not recorded |
| Parameter sweep | None specified |
| Output trace/expression | Not recorded |

## Selected evidence

Save a small useful plot with labeled axes and units, and a compact table of important values. Record exactly how those values were obtained. Keep run warnings and convergence problems in the project note.

## Reference circuit included

[`rc-step-reference.cir`](rc-step-reference.cir) uses 10 kΩ, 1 µF and a 3.3 V pulse.
Its zero transient print step is rejected by ngspice 44.2. Keep the reference
intact. The command below changes only a generated copy, setting a positive
10 µs print step, retaining the 10 µs maximum step and sampling `V(out)` at
one and five time constants.

See [the analytical RC example](../../examples/github-setup/rc-step-response.md). If you copy this template into another folder, update this relative link or replace it with the project's own analytical record.

### Check a copy with sed, ngspice and Python 3

Copy this template directory to a fresh, isolated location and run the commands
from that copy. Generated inputs and logs stay in its `build/` directory.

For the initially uncharged capacitor, the ideal step predicts
`V(out) = 3.3 V × (1 − exp(−t / 10 ms))`. Use a 0.001 V absolute tolerance
for this synthetic check. It allows for the 1 ns rise, numerical integration,
interpolation and printed precision. It does not represent component uncertainty.

```bash
mkdir -p build &&
sed '/^\.tran 0 50m 0 10u$/c\
.tran 10u 50m 0 10u\
.meas tran v10 FIND v(out) AT=10m\
.meas tran v50 FIND v(out) AT=50m
' rc-step-reference.cir > build/rc.cir &&
ngspice -n -b build/rc.cir > build/rc.log 2>&1 &&
python3 check_measure.py build/rc.log v10 2.085997844 0.001 &&
python3 check_measure.py build/rc.log v50 3.277764775 0.001
```

Inspect `build/rc.log` for diagnostics. Keep the commands chained so a failed run
cannot pass on an old log. Omit `-r` so batch mode evaluates the measurements.
[`check_measure.py`](check_measure.py) checks only the named scalar. It requires
one finite `name = value` result. It compares the printed decimal values directly.
Exit 0 means the absolute error is at or below the tolerance, 1 means it exceeds
the tolerance, and 2 means invalid input, unreadable data or an arithmetic error.
For another circuit, change the `.meas ... FIND` names and derive new expected
values and tolerances in the same units before running. For a negative value
in scientific notation such as `-1e-3`, insert `--` before the log path.

| Sample and unit | Prediction | Allowed absolute error | Simulated value | Error and verdict |
| --- | --- | --- | --- | --- |
| [Name, time, unit] | [Independent basis] | [Limit and reason] | Pending | Pending |

## Conclusion

Compare the actual simulated result with the predicted value. Explain any difference before calling it a model failure. State what remains unverified on hardware.
