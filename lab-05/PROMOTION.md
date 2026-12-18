# Promotion

## Image build

The application image is built once and pushed to GitHub Container Registry (GHCR). The pipeline resolves its SHA-256 digest and uses the same image digest for both integration and production.

## Deployment flow

The edge stack is deployed first. It provides the only published port and routes requests to the integration and production proxies.

The integration environment is deployed and checked before production deployment is allowed.

## Integration

Pull requests trigger validation and a Terraform plan for integration. They do not deploy changes to production.

Integration has its own database, application secret, database password, and application configuration.

## Production

Production deployment is restricted to pushes to the `main` branch and is protected by GitHub Environment rules.

Production uses the same application image digest as integration, but has separate database resources, credentials, and configuration.

## Terraform state

The edge, integration, and production roots use three independent remote HTTP states. Each state is locked during Terraform operations.

## Promoted image

The same image digest is deployed to integration and production:

`ghcr.io/alienmasterr/catshop-lab5@sha256:7e3178fd90bf14e60824daaf162cae4150d38f32f010232923d20b9fe5b39060`