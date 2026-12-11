FROM python:3.9-slim

WORKDIR /opt/app

RUN apt-get update && \
    apt-get install -y \
      python3-sphinx \
      nodejs \
      npm \
      make \
      texlive-latex-extra  \
      texlive-fonts-extra \
      texlive-xetex \
      latexmk  \
      texlive-lang-greek  \
      texlive-lang-polish  \
      texlive-lang-portuguese \
      texlive-lang-spanish \
      texlive-lang-french \
      wget  \
      pandoc \
      libopengl0 \
      libxcb-cursor0 \
      libxkbcommon-x11-0 \
      librsvg2-bin

RUN wget -nv -O- https://download.calibre-ebook.com/linux-installer.sh | sh /dev/stdin
RUN pip install sphinx-sitemap sphinx-design Pillow fonttools
RUN npm install grunt &&  npm install -g grunt

CMD ["/bin/bash"]
