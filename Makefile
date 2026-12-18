.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1590 demo
grafico:
	./bin/ara1590 grafico assets/grafico.svg
serve:
	./bin/ara1590 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1590 grafico /tmp/ara1590-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1590-grafico-check.svg
	./bin/ara1590 demo > /dev/null
	./bin/ara1590 assess exemplo/documentos.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
