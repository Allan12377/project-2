# 4. Docker volumes and networks

## A. Volumes keep data after a container is removed
A container's writable layer is temporary. A volume stores data separately.

Run:
```bash
docker volume create my-data
docker run -d --name saved-counter -v my-data:/data alpine sh -c "echo Hello-from-volume > /data/message.txt && sleep 3600"
docker exec saved-counter cat /data/message.txt
docker rm -f saved-counter
docker run --rm -v my-data:/data alpine cat /data/message.txt
```
You should still see `Hello-from-volume` after deleting the first container. The named volume kept the file.

## B. Networks let containers communicate
```bash
docker network create my-network
docker run -d --name web-one --network my-network nginx
docker run --rm --network my-network busybox wget -qO- http://web-one
```
The second container can reach the first by its container name because both share the network.

Clean up:
```bash
docker rm -f web-one
docker network rm my-network
docker volume rm my-data
```
