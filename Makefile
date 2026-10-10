FOLDER ?= build/RCHub_DIY

.PHONY: package

package:
	rm -rf $(FOLDER)
	rm -f $(FOLDER).zip

	mkdir -p $(FOLDER)
	
	cp -r "RCHub Go" $(FOLDER)/
	cp -r "RCHub X"  $(FOLDER)/
	cp DEMO.txt      $(FOLDER)/
	
	find "$(FOLDER)" -name ".DS_Store" -print0 | xargs -0 rm 

	(cd $(FOLDER) && zip -r ../RCHub-DIY-$(shell date +%y%m%d).zip .)
