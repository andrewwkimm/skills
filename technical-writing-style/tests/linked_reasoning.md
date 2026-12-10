# Image cache after a deploy

The image cache starts empty after each deploy, because the deploy job clears the thumbnail bucket before it ships the new build. When the first visitors load a gallery, every thumbnail misses the cache and the workers resize the originals on demand, which means the first few minutes after a release carry most of the resize load for the day.

We could keep the bucket across deploys instead of clearing it, since the thumbnail format has not changed in the last four releases. However, a release that changes the format would then serve stale thumbnails until each entry expired, unless the deploy job cleared only the entries written in the old format. In practice the format changes rarely enough that a manual purge on those releases costs less than the resize spike on every other one.

I plan to stop clearing the bucket on Monday and to add a purge step that runs only when the release notes mark a format change. The step reads the format version from the build manifest, so it needs no new setting. If the resize load after the next deploy stays near the daily average, the change stays in place.
