# Docker troubleshooting

## Docker container keeps restarting (crash loop)

When a Docker container repeatedly restarts, first inspect its current state and exit information with `docker ps -a`. Check the application output with `docker logs --tail 100 CONTAINER_NAME`. The logs often show a missing environment variable, failed dependency, invalid configuration, or application startup exception.

Inspect the container details with `docker inspect CONTAINER_NAME`. Review the exit code, health status, mounted volumes, port mappings, and restart policy. If the container exits with code 137, investigate whether it was terminated because of memory pressure or an out-of-memory event.

Check whether the image has the correct command and entry point, and confirm that required files and environment variables are present. If the application depends on a database or another service, verify that dependency is healthy and reachable from the container network.

After correcting the underlying issue, start the container again and follow its logs with `docker logs -f CONTAINER_NAME`. Avoid repeatedly restarting a container before checking the logs; a restart policy does not fix an application crash.

## Docker image build fails

Read the first meaningful error in the build output. Check the Dockerfile path, build context, copied file names, dependency lock files, and network access to package registries. Rebuild after fixing the root cause with `docker build -t app:local .`.
