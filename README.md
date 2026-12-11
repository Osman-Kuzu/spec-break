# spec-break

Two OpenAPI files. spec-break prints response fields that disappeared and parameters that became required.

```
python spec-break.py old.json new.json
```

```
removed field: GET /users name
parameter required: GET /users limit
```

Exit code is 1 when either list is non-empty. It reads the files you pass. It does not call the API. $ref is not followed.

```
python test_spec-break.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): Following $ref, and request-body fields that became required.
