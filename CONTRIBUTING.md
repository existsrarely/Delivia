# Contributing to Delivia

Thanks for taking an interest. Delivia is a prototype, so small, well-tested improvements and honest feedback are both valuable.

## Before you start

- For questions and ideas, use [Discussions](https://github.com/existsrarely/Delivia/discussions).
- For bugs and concrete proposals, open an issue. Issues labelled `good first issue` are scoped for a first contribution.
- Please comment on an issue before starting work on it, so effort is not duplicated.

## Run it locally

The prototype needs Python 3 and no third-party packages:

```bash
cd VisionX
python server.py
```

Then open <http://localhost:8000>. The traveller, restaurant and driver screens are under `VisionX/public/`, and the API lives in `VisionX/server.py`.

## Run the tests

```bash
cd VisionX
python -m unittest test_delivia -v
```

Add or update a test when you change matching, ETA or order behaviour.

## Safety rule that does not change

Hand-off happens **only at a safe pull-over point — never to a moving vehicle**. Please do not propose or implement anything that encourages a driver to interact with the app, or collect food, while moving. Changes that weaken that rule will not be merged.

## Pull requests

1. Fork the repository and create a branch from `main`.
2. Keep the change focused; explain the problem and your approach in the pull request.
3. Run the tests and say what you ran.
4. Do not commit generated files such as `__pycache__/`, local data or secrets.

Be kind and specific in reviews and discussions. Prototype data is sample data — never add real personal, payment or location data.
