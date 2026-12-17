FOLDER ?= build/RCHub_DIY

.PHONY: package docs manual features

docs:
	python3 tools/docs_pdf.py

manual:
	python3 tools/docs_pdf.py USER_MANUAL

features:
	python3 tools/docs_pdf.py FEATURES


package:
	rm -rf $(FOLDER)
	rm -f $(FOLDER).zip

	mkdir -p $(FOLDER)
	
	cp -r "RCHub Go" $(FOLDER)/
	cp -r "RCHub X"  $(FOLDER)/
	cp DEMO.txt      $(FOLDER)/
	
	find "$(FOLDER)" -name ".DS_Store" -print0 | xargs -0 rm 

	(cd $(FOLDER) && zip -r ../RCHub-DIY-$(shell date +%y%m%d).zip .)
