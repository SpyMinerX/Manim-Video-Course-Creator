# Contributing

Bug reports, ideas and pull requests are welcome.

## Report a bug or suggest something
Open an [issue](../../issues/new/choose). For a bug, say what you did, what happened and which version and system you use. Please do not attach courses or recordings that are not meant for the public.

Found a security problem? See [SECURITY.md](SECURITY.md), not the public issues.

## Change the code
1. Fork the repository, create a branch from `main` and set it up as described in the [README](README.md) under *Run from source*.
2. Read [AGENTS.md](AGENTS.md): it holds the rules for changes, for people as well as for AI agents. The most important ones:
   - Nothing about a single course belongs in the code.
   - Never delete or overwrite recordings.
   - The `.course` format, the built-in animations, [COURSE_FORMAT.md](COURSE_FORMAT.md) and the tests change together. Older files must stay loadable.
3. Run the tests: `python -m unittest discover tests`
4. Open a pull request to `main` that does one thing and says why. It can be merged when the check *Tests* has passed.

Colours, spacing and timing of the videos are described in [DESIGN.md](DESIGN.md).

## Branches and releases
- **`main`** is the current state of development. Changes get in only through pull requests, which are squashed into one commit.
- **`release`** is the latest published version. It only gets pull requests from `main`, merged with a merge commit.
- **Tags** such as `v1.2.0` are set on `release`. A tag builds the app for all systems and publishes it. Tags are never moved.

To publish a version (maintainer): update [CHANGELOG.md](CHANGELOG.md) on `main`, merge `main` into `release`, then

```sh
git fetch origin && git tag -s v1.2.0 origin/release -m v1.2.0 && git push origin v1.2.0
```

## License of contributions
By contributing you agree that your contribution is published under the [license](LICENSE.md) of this project, and you confirm that you are allowed to give it.
