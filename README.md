# epson-inkjet-printer-escpr — empacotamento Fedora (branch `fedora`)

- `main`: espelho intocado do código GPL publicado pela Epson.
- `fedora`: este spec + `.copr/Makefile`.

## Atualizar para uma versão nova da Epson
1. Baixe `epson-inkjet-printer-escpr-X.Y.Z-1.tar.gz` (ou o `.src.rpm`) no Epson Download Center.
2. No `main`, substitua a árvore pelo conteúdo novo, faça commit e anote o hash do commit.
3. No `fedora`, ajuste `Version:`, `%global commit` (o hash) e o `%changelog` no spec.

## COPR
Pacote do tipo SCM: clone URL deste repositório, committish `fedora`,
método de SRPM `make_srpm` (usa `.copr/Makefile`). Chroots: fedora-44, fedora-45, rawhide.

## Notas
- Filtro em `/usr/lib/cups/filter`, PPDs em `/usr/share/ppd/epson-inkjet-printer-escpr` (fora de `/opt`).
- Substitui o pacote antigo do Fedora (1.7.21, até o F41) e o RPM da Epson, que têm o mesmo nome.
- Depois de instalar, readicione a impressora no CUPS para que ela pegue o PPD do novo caminho.
