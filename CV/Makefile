PROFILES := cv cv-ml cv-econ-ai cv-genetics cv-quant
FULL_TIME := $(addprefix full-time-,$(PROFILES))
PART_TIME := $(addprefix part-time-,$(PROFILES))

.PHONY: all $(FULL_TIME) $(PART_TIME)
all: $(FULL_TIME) $(PART_TIME)

$(FULL_TIME):
	latexmk -pdf -outdir=_build -interaction=nonstopmode -halt-on-error -jobname=$@ -usepretex='\def\cvGraduationYear{2027}\def\cvGraduationNote{Expected graduation: Spring 2027\newline}' $(patsubst full-time-%,%,$@).tex

$(PART_TIME):
	latexmk -pdf -outdir=_build -interaction=nonstopmode -halt-on-error -jobname=$@ $(patsubst part-time-%,%,$@).tex
