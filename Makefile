IMAGE_NAME := ghcr.io/vladmueller/weasyprint-service
IMAGE_TAG  := latest

.PHONY: docker-build
docker-build:
	docker build -t $(IMAGE_NAME):$(IMAGE_TAG) .

.PHONY: docker-push
docker-push:
	docker push $(IMAGE_NAME):$(IMAGE_TAG)
