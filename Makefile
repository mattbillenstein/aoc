.PHONY: all install clean realclean check measure

SHELL=/bin/bash
 
DAYS := $(shell ls */[0-9][0-9]/input.txt | sed -e 's:/input.txt::')
OUTPUTS := $(DAYS:%=%/output.txt)

all: ../aoc-input $(OUTPUTS) $(OUTPUTS_MOD) check.txt
install: .installed
clean:
	rm -fR */*/output.txt check.txt */*/p */*/p.exe */*/__pycache__
realclean:
	rm -fR */*/output.txt check.txt */*/p */*/p.exe */*/__pycache__ .installed
check:
	make clean && time make -s -j$(shell nproc) all && git status
measure:
	make clean && time make -s all | sort -k2n && git status

.installed: requirements.txt install.sh
	./install.sh
	touch .installed

../aoc-input:
	git clone git@github.com:mattbillenstein/aoc-input.git ../aoc-input

define DAYRULE
$D/output.txt: $D/*.py $D/input*.txt .installed
	./run.sh $D
endef

$(foreach D,$(DAYS),$(eval $(DAYRULE)))

check.txt: $(OUTPUTS) $(shell ls */*/answers.txt) check.sh .installed
	yes | ./check.sh > check.txt
