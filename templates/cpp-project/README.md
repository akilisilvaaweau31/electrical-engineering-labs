# [C or C++ project name]

**Purpose:** [One engineering or programming problem]

**State:** Starter only. Project verification pending.

Copy this directory. Keep `src/main.c` for C17, `src/main.cpp` for C++20, or both.
Remove any unused source before configuring. Each prints its language and exits successfully.

## Inputs and behavior

| Input | Type and unit | Accepted range | Invalid-input behavior |
| --- | --- | --- | --- |
| [Name] | [Type/unit] | [Range] | [Reject / report / defined fallback] |

**Output:** [Meaning, units, format, and precision]

**Mathematical model:** [Equation, assumptions, and references if applicable]

## Suggested layout

| Path | Purpose |
| --- | --- |
| `src/` | Implementation source |
| `include/` | Headers when the project actually needs them |
| `tests/` | Meaningful verification cases when needed |
| `examples/` | Small nonprivate input examples |
| `docs/` | Design explanations or output figures |
| `build/` | Local generated outputs; normally ignored |

Create only the directories the project uses. Do not add a framework before a simple compiler command becomes inadequate.

## Build

Run from the copy. Record the source revision, OS, compiler and build tool versions,
commands, warnings and exit status. Choose one build method.

For MSYS2, use the UCRT64 shell with its GCC toolchain and GNU Make.
Check `command -v gcc g++ make`. Append `.exe` to executable names in the
direct build, run and debugger examples on Windows.

For a single file with GCC, run just the applicable compiler line.

```bash
mkdir -p build
gcc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/main.c -o build/starter-c
g++ -std=c++20 -Wall -Wextra -Wpedantic -O0 -g src/main.cpp -o build/starter-cpp
```

With GNU Make, a POSIX shell and GCC-compatible compilers, use the following.

```bash
make CC=gcc CXX=g++
```

Make selects `.exe` when `OS=Windows_NT` or `MSYSTEM` is nonempty. To override it,
pass `EXEEXT=.exe` or `EXEEXT=` to Make. Use the same suffix setting for
`make clean` before switching suffixes, compilers or flags.

The Makefile defaults to `-O0 -g` even with exported `CFLAGS` or `CXXFLAGS`.
Override these on the Make command line. For a strict check, try
`make -B CC=gcc CXX=g++ CFLAGS="-O0 -g -Werror" CXXFLAGS="-O0 -g -Werror"`.

With CMake 3.21+ and a single-configuration generator, use a fresh build directory
when switching compilers or changing languages.

```bash
cmake -S . -B build/cmake -DCMAKE_BUILD_TYPE=Debug
cmake --build build/cmake --verbose
```

For a multi-configuration generator, omit `-DCMAKE_BUILD_TYPE=Debug`, build with
`--config Debug` and look under `build/cmake/Debug/`.

## Run

Run the applicable executable. These paths use Make. For direct builds use
`build/`, or for single-configuration CMake use `build/cmake/`.

```bash
./build/make/starter-c      # C starter
./build/make/starter-cpp    # C++ starter
```

Investigate warnings before trusting output. With GCC, `-g` includes debug information
and `-O0` simplifies stepping. If GDB is available, try `gdb ./build/make/starter-c`,
then `start`, `next` and `bt` to inspect control flow and the call stack.
Record non-default debugger settings and any warnings. For your own program,
record the arguments and inputs. Include representative output only after
running that program and checking its results.

## Verification

Choose cases that could expose an actual error:

- A normal input with an independently calculated result.
- A boundary input.
- Invalid input and the expected response.
- A case that exercises a relevant numerical limitation.

| Case | Input | Expected result and basis | Observed result | Status |
| --- | --- | --- | --- | --- |
| [Case] | [Input] | [Independent basis] | Not run | Pending |

Use automated tests when they are worthwhile for the behavior. Do not add a test merely to assert that a constant equals itself.

## Design and limitations

Explain type choices, rounding/overflow behavior, error handling, and one important tradeoff. Document unsupported inputs or environments.

## Contribution and references

Identify original work, external code, AI assistance, and what you checked personally.

## Next step

[One concrete development task.]
