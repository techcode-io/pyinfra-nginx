from pyinfra_nginx import install

# Any nginx.org stable release older than DEFAULT_VERSION: the e2e test installs it first, then
# runs the default install() to check the version change upgrades nginx in place.
install(version="1.30.8")
