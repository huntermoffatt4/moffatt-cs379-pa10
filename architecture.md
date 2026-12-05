# USILang Architecture

```mermaid
flowchart TD
    A[Source File] --> B[PA2 - Lexer]
    B --> C[PA3 - Parser]
    C --> D[PA4 - Symbol Table]
    D --> E[PA7 - Evaluation]
    E --> F[Runtime Environment and Cells]
    F --> G[Program Output]

    H[PA1 - Grammar] -.-> B
    H -.-> C

    I[PA5 - Scope Resolver]
    J[PA6 - Frames]
    K[PA7 - Parameters and Closures]
    L[PA8 - Dispatcher]
    M[PA9 - Heap]
    N[PA10 - Channels]

    J -.-> K
    K -.-> L
    M -.-> N

    subgraph Runtime Components
        I
        J
        K
        L
        M
        N
    end

    classDef extended fill:#dbeafe,stroke:#2563eb,color:#000
    class H,B,C extended
```

## Compound Assignment Extension

The grammar, lexer, and parser were modified to support the
compound assignment operators +=, -=, *=, and /=.

The parser converts compound assignments into existing Assignment
and BinOp AST nodes. This allows the existing symbol table and
evaluator to process compound assignments without introducing
additional AST node types.

The additional runtime components are verified through their
original Python API tests.