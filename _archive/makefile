clean:
	# aux files
	@rm *.aux ./pdf/*.aux 2>/dev/null || true
	# log files
	@rm *.log ./pdf/*.log 2>/dev/null || true
	# nav files
	@rm *.nav ./pdf/*.nav 2>/dev/null || true
	# out files
	@rm *.out ./pdf/*.out 2>/dev/null || true
	# snm files
	@rm *.snm ./pdf/*.snm 2>/dev/null || true
	# toc files
	@rm *.toc ./pdf/*.toc 2>/dev/null || true
	# gz files
	@rm *.gz ./pdf/*.gz 2>/dev/null || true
	# remove .pdf only from 'base' directory
	@rm *.pdf 2>/dev/null || true

harmonics:
	pdflatex -job-name ./pdf/harmonics standalone.tex

harmonics2:
	pdflatex -job-name ./pdf/harmonics2 standalone-02.tex

psd:
	pdflatex -job-name ./pdf/PowerSpectralDensity PowerSpectralDensity.tex
	$(MAKE) clean
