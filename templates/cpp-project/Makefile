# GNU Make, a POSIX shell and GCC-compatible compilers.
WARNINGS := -Wall -Wextra -Wpedantic
DEPFLAGS = -MMD -MP -MF $@.d -MT $@
CFLAGS := -O0 -g
CXXFLAGS := -O0 -g

# MSYS2 sets MSYSTEM. Override EXEEXT on the make command line if needed.
EXEEXT := $(if $(or $(filter Windows_NT,$(OS)),$(MSYSTEM)),.exe)
C_APP := build/make/starter-c$(EXEEXT)
CPP_APP := build/make/starter-cpp$(EXEEXT)

.PHONY: all clean
all: $(if $(wildcard src/main.c),$(C_APP)) \
     $(if $(wildcard src/main.cpp),$(CPP_APP))
	@test -n "$^" || { echo "Expected src/main.c or src/main.cpp" >&2; exit 1; }

build/make:
	mkdir -p $@

$(C_APP): src/main.c Makefile | build/make
	$(CC) $(CPPFLAGS) -std=c17 $(WARNINGS) $(CFLAGS) $(DEPFLAGS) $< $(LDFLAGS) -o $@ $(LDLIBS)

$(CPP_APP): src/main.cpp Makefile | build/make
	$(CXX) $(CPPFLAGS) -std=c++20 $(WARNINGS) $(CXXFLAGS) $(DEPFLAGS) $< $(LDFLAGS) -o $@ $(LDLIBS)

-include $(C_APP).d $(CPP_APP).d

clean:
	$(RM) $(C_APP) $(CPP_APP) $(C_APP).d $(CPP_APP).d
