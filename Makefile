# Build the site: make build (to build/dirhtml), or make livehtml to serve
# it with live reload at http://127.0.0.1:9000; make clean removes the build.
# Written by the export from the private repository; do not edit here.
VENVBIN = .venv/bin

.PHONY: build livehtml clean
build:
	$(VENVBIN)/sphinx-build -b dirhtml source build/dirhtml

livehtml:
	$(VENVBIN)/sphinx-autobuild --port 9000 -b dirhtml source build/dirhtml

clean:
	rm -rf build
