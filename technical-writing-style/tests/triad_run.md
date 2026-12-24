# Inline triad fixture

The new runner cut build time, memory use, and image size. It also simplified the config, the cache keys, and the retry policy. The team noticed on the first day. Reviews got shorter because the diff no longer carried generated files, and nobody has asked for the old runner back. The migration touched the CI config, the base image, and the deploy script, and each change shipped on its own day. The rollback path stays until the end of the quarter.
