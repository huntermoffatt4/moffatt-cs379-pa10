import sys
import time

from lexer import tokenize
from parser import parse, Declaration, Assignment
from symtable import Environment, check_program
from parameters import Cell, evaluate, assign_through
from gc_heap import GCHeap, HeapNode
from channels import Channel, producer_consumer_driver


# Measures the time of each language stage
def benchmark_language():
    print("\n--- Language Performance ---")

    # Creates a program containing 10,001 statements
    count = 10000
    source = "let attendees = 0;\n"
    source += "attendees += 2 * 3;\n" * count

    # Lexer
    start = time.perf_counter()
    tokens = tokenize(source)
    lexer_time = time.perf_counter() - start

    # Parser
    start = time.perf_counter()
    tree = parse(tokens)
    parser_time = time.perf_counter() - start

    # Name checking
    start = time.perf_counter()
    check_program(tree)
    semantic_time = time.perf_counter() - start

    # Evaluation
    start = time.perf_counter()
    runtime = Environment()

    for stmt in tree.statements:
        value = evaluate(stmt.expr, runtime)

        if isinstance(stmt, Declaration):
            runtime.define(stmt.name, Cell(value))

        elif isinstance(stmt, Assignment):
            assign_through(runtime, stmt.name, value)

    evaluation_time = time.perf_counter() - start

    result = runtime.resolve("attendees").value
    assert result == count * 6

    print(f"Statements: {len(tree.statements)}")
    print(f"Tokens: {len(tokens)}")
    print(f"Lexer time: {lexer_time:.6f} seconds")
    print(f"Parser time: {parser_time:.6f} seconds")
    print(f"Name checking time: {semantic_time:.6f} seconds")
    print(f"Evaluation time: {evaluation_time:.6f} seconds")
    print(f"Final result: {result}")

    # Determines which language stage took the longest
    times = {
        "Lexer": lexer_time,
        "Parser": parser_time,
        "Name checking": semantic_time,
        "Evaluation": evaluation_time
    }

    bottleneck = max(times, key=times.get)
    print(f"Largest language bottleneck: {bottleneck}")


# Measures the heap under load
def benchmark_heap():
    print("\n--- Heap Performance ---")

    heap = GCHeap()
    handles = []
    count = 10000

    # Allocates objects on the heap
    for i in range(count):
        handles.append(heap.allocate(i))

    peak = heap.live_count()

    print(f"Objects allocated: {count}")
    print(f"Peak live objects: {peak}")

    # Releases each object's reference
    for handle in handles:
        heap.decref(handle)

    handles.clear()

    print(f"Live objects after release: {heap.live_count()}")

    assert peak == count
    assert heap.live_count() == 0

    # Use cycles to test reference counting
    node_a = HeapNode()
    node_b = HeapNode()

    a = heap.allocate(node_a)
    b = heap.allocate(node_b)

    # Creates references between objects
    node_a.fields["next"] = b
    heap.incref(b)

    node_b.fields["next"] = a
    heap.incref(a)

    # Releases the original references
    heap.decref(a)
    heap.decref(b)

    print(f"Live objects remaining in cycle: {heap.live_count()}")

    assert heap.live_count() == 2


# Measures channel throughput
def benchmark_channels():
    print("\n--- Channel Performance ---")

    heap = GCHeap()
    capacity = 100
    count = 10000

    channel = Channel(capacity, heap)
    values = list(range(count))

    # Measures producer and consumer execution time
    start = time.perf_counter()

    delivered = producer_consumer_driver(heap, values, channel, num_consumers=1)

    elapsed = time.perf_counter() - start

    throughput = len(delivered) / elapsed

    assert len(delivered) == count
    assert [value for handle, value in delivered] == values
    assert heap.live_count() == 0

    print(f"Channel capacity: {capacity}")
    print(f"Messages sent: {count}")
    print(f"Messages received: {len(delivered)}")
    print(f"Elapsed time: {elapsed:.6f} seconds")
    print(f"Throughput: {throughput:.2f} messages/second")
    print(f"Remaining heap objects: {heap.live_count()}")


if __name__ == "__main__":
    print("USILang Performance Measurements")
    print(f"Python version: {sys.version.split()[0]}")

    benchmark_language()
    benchmark_heap()
    benchmark_channels()

    print("\nAll performance measurements completed.")