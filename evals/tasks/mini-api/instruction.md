A code repository is available in the `/app` directory. Add pagination to `GET /items`:

- a `limit` query parameter: how many items to return, from 1 to 100, default 20;
- an `offset` query parameter: how many items to skip from the start, 0 or more, default 0;
- invalid values (out of range, not an integer) are rejected with a client error, not a 500.

Existing behaviour of `GET /items/{item_id}` must not change.
