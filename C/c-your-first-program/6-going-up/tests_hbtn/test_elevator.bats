#!/usr/bin/env bats

CFLAGS='-Wall -Werror -Wextra -pedantic -std=c11'

setup_file() {
	export PROG="$BATS_FILE_TMPDIR/elevator"
	# shellcheck disable=SC2086
	cc $CFLAGS "$HBTN_SUBMISSION_DIR/elevator.c" -o "$PROG" > "$BATS_FILE_TMPDIR/cc.log" 2>&1 || rm -f "$PROG"
}

setup() {
	SRC="$HBTN_SUBMISSION_DIR/elevator.c"
	BIN="$PROG"
	WORK="$BATS_TEST_TMPDIR"
	printf '%s\n' 'Take the elevator to floor 3' > "$WORK/expected"
}

hint() {
	printf '%s\n' "$@"
	return 1
}

# same_output <expected-file> <actual-file>: prints expected/got on mismatch.
same_output() {
	cmp -s "$1" "$2" && return 0
	echo "expected:"
	cat "$1"
	echo "got:"
	if [ -s "$2" ]; then
		cat "$2"
		[ -z "$(tail -c 1 "$2")" ] || echo
	else
		echo "(nothing)"
	fi
	if [ -s "$2" ] && [ -n "$(tail -c 1 "$2")" ]; then
		echo "your output does not end with a new line"
	fi
	return 1
}

needs_build() {
	[ -x "$BIN" ] || hint "your program does not compile: fix the errors shown in 'compiles with the project flags' first"
}

@test "elevator.c exists" {
	[ -f "$SRC" ] || hint "create elevator.c in this task's folder"
}

@test "compiles with the project flags" {
	[ -f "$SRC" ] || hint "create elevator.c in this task's folder"
	if [ ! -x "$BIN" ]; then
		cat "$BATS_FILE_TMPDIR/cc.log"
		hint "fix the first error above, compile again, and repeat"
	fi
}

@test "prints the example output" {
	needs_build
	"$BIN" > "$WORK/out" 2> /dev/null || true
	same_output "$WORK/expected" "$WORK/out"
}

@test "exits with status 0" {
	needs_build
	"$BIN" > /dev/null 2>&1 && code=0 || code=$?
	[ "$code" -eq 0 ] || hint "expected exit status 0, got $code"
}

@test "follows the project style" {
	command -v clang-format > /dev/null || skip "clang-format is not installed"
	[ -x "$BIN" ] || skip "fix the compile errors first"
	if ! (cd "$HBTN_SUBMISSION_DIR" && clang-format --dry-run --Werror elevator.c > /dev/null 2>&1); then
		hint "your code is not formatted to the project style" "see what to change with: clang-format elevator.c | diff -u elevator.c -"
	fi
}

@test "starter lines are unchanged" {
	grep -Fq 'int floor_number = 3;' "$SRC" || hint 'this starter line is missing or changed: int floor_number = 3;' 'keep this line exactly as given: the checker changes its value'
}
