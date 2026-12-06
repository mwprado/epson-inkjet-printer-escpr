# Usado pelo COPR (SCM, método make_srpm): baixa o Source0 da tag e gera o SRPM.
srpm:
	dnf -y install rpmdevtools rpm-build
	spectool -g -C $(outdir) $(spec)
	cp -p $(CURDIR)/*.patch $(outdir)/ 2>/dev/null || :
	rpmbuild -bs \
	    --define "_sourcedir $(outdir)" \
	    --define "_srcrpmdir $(outdir)" \
	    $(spec)
