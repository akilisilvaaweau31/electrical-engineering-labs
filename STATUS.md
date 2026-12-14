# Repository status

**Last updated:** 2026-12-14

**Purpose:** Electrical engineering learning and portfolio work, with embedded systems/firmware and digital hardware as the main direction.

## Verified starting point

The inspected starting snapshot was [`b4bfdf06be8c78235b1ee76b4540e34e2c567fa6`](https://github.com/akilisilvaaweau31/electrical-engineering-labs/tree/b4bfdf06be8c78235b1ee76b4540e34e2c567fa6). It contained the root README and `.gitignore`, plus a README in each of these folders:

`c-programming/`, `circuits/`, `digital-logic/`, `embedded/`, `ltspice/`, `pcb-design/`, and `projects/`.

That inventory establishes what was present in this repository snapshot. It does not establish what work may exist elsewhere.

## Setup material added

| Material | What it provides | Evidence status |
| --- | --- | --- |
| [Portfolio index](PORTFOLIO_INDEX.md) | Existing subject map and honest project register | Organizational reference |
| [Practical guides](docs/github-setup/START_HERE.md) | Day-to-day workflow, reproducibility, learning, and presentation | Authored guidance |
| [Templates](templates/README.md) | Lab, source project, hardware, research, decision, and handoff forms | Blank or instructional templates |
| [ADC example](examples/github-setup/adc-quantization.md) | Declared ideal quantization model and worked arithmetic | Analytical reference; arithmetic checked |
| [RC example](examples/github-setup/rc-step-response.md) | Ideal RC step-response derivation and calculated values | Analytical reference; arithmetic checked |
| [RC netlist](templates/spice-project/rc-step-reference.cir) | Original reference input for a future simulation | Source authored; simulation not run |
| [Agent guidance](AGENTS.md), issue forms, and PR template | Clear collaboration and evidence expectations | Repository process material |

The new example material was created with AI assistance for this setup. It is not evidence of completed Akili coursework, software implementation, a hardware build, or device validation.

## Verification scope

The following checks refer to the original setup on 2026-11-25.

- Local links in the new Markdown material were checked.
- The ADC bin-width and RC calculation values were checked programmatically.
- CSV forms were checked to contain headers only.
- The new content was reviewed for unsupported achievement claims, private data, and third-party material.

No C/C++ program was built by this setup. No SPICE simulation or physical measurement was performed. No automatic execution workflow is supplied.

## R02 template checks (2026-12-14)

R02 revises the R01 infrastructure candidate based on `bd490d7`.
Owner review and integration are pending. These AI-assisted checks used
isolated copies on Debian 13. Windows/MSYS2 runtime testing was not performed.

- The [C17 and C++20 starters](templates/cpp-project/README.md) printed `C starter`
  and `C++ starter` with GCC/G++ 14.2, Make 4.4.1 and CMake 3.31.6 Debug.
  GDB 16.3 stepped through both despite read-only `/proc` warnings.
- The [ngspice copy and numerical checks](templates/spice-project/README.md) used
  ngspice 44.2 CLI and Python 3.12.14. The synthetic RC simulation gave
  2.085998 V at 10 ms and 3.277765 V at 50 ms, both within 1 mV of prediction.
  The original reference retains its zero print step. No bench measurements were taken.

## Current next step

See [NEXT_SESSION.md](NEXT_SESSION.md) for one small engineering task: turn the ADC analytical reference into an original, explained C++ exercise and record the actual build/run evidence when it is done.

## Update this file when

A real project gains new source, a meaningful verification result, a simulation, or a measurement. Link the evidence and preserve the difference between what is planned and what has happened.
