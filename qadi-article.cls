% File: qadi-article.cls
% Date: 2025-10-29
% QADI-branded research article class (ledger-first; no SI in main text)

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{qadi-article}[2025/10/29 v1.0 QADI article class]

% ---------- Options ----------
\newif\ifqadi@cover
\qadi@covertrue              % default: cover page + standard title page
\DeclareOption{coverpage}{\qadi@covertrue}
\DeclareOption{compact}{\qadi@coverfalse} % single, elegant title page
\DeclareOption{draft}{\PassOptionsToClass{draft}{article}}
\DeclareOption{final}{\PassOptionsToClass{final}{article}}
\DeclareOption{oneside}{\PassOptionsToClass{oneside}{article}}
\DeclareOption{twoside}{\PassOptionsToClass{twoside}{article}}
\ProcessOptions\relax

% ---------- Base class ----------
\LoadClass[11pt]{article}

% ---------- Packages ----------
\RequirePackage[T1]{fontenc}
\RequirePackage[utf8]{inputenc}
\RequirePackage{lmodern}
\RequirePackage{microtype}
\RequirePackage{amsmath,amssymb,amsthm}
\RequirePackage{graphicx}
\RequirePackage{xcolor}
\RequirePackage{hyperref}
\RequirePackage{geometry}
\RequirePackage{titlesec}
\RequirePackage{fancyhdr}
\RequirePackage{enumitem}
\RequirePackage[authoryear]{natbib}
\RequirePackage{breakcites}
\RequirePackage{booktabs}
\RequirePackage{tabularx}

% ---------- Geometry & layout ----------
\geometry{
  letterpaper,
  margin=1in,
  headheight=14pt,
  headsep=18pt,
  footskip=24pt
}

\setlength{\parskip}{0.5\baselineskip}
\setlength{\parindent}{0pt}
% ----- Page geometry adjustments -----
\setlength{\headheight}{34.74318pt}
\addtolength{\topmargin}{-11.62321pt}
% ---------- Colors ----------
\definecolor{qadiBlue}{RGB}{0,72,132}
\definecolor{qadiGray}{gray}{0.35}
\definecolor{qadiLightGray}{gray}{0.75}

\hypersetup{
  colorlinks=true,
  linkcolor=qadiBlue,
  citecolor=qadiBlue,
  urlcolor=qadiBlue,
  pdfauthor={QADI},
  pdftitle={QADI Article},
  pdfsubject={QADI Research Article},
  pdfkeywords={QMU, APM, Aether, ledger},
  pdfcreator={LaTeX}
}

% ---------- Headings ----------
\titleformat{\section}
  {\normalfont\Large\bfseries\color{qadiBlue}}
  {\thesection}{1em}{}
\titleformat{\subsection}
  {\normalfont\large\bfseries\color{qadiBlue}}
  {\thesubsection}{1em}{}
\titleformat{\subsubsection}
  {\normalfont\normalsize\bfseries\color{qadiBlue}}
  {\thesubsubsection}{1em}{}

% ---------- Header / footer ----------
\pagestyle{fancy}
\fancyhf{}
\lhead{\color{qadiGray}\leftmark}
\rhead{\color{qadiGray}\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\headrule}{\hbox to\headwidth{%
  \color{qadiLightGray}\leaders\hrule height \headrulewidth\hfill}}
\renewcommand{\footrulewidth}{0pt}

% ---------- QADI branding ----------
\newcommand{\QADILogo}{qadi_logo_small.png} % logo file expected in project root
\newcommand{\QADIVersion}{Version 1.0}
\newcommand{\QADIDate}{December 14, 2025}

\newcommand{\QADIInstitution}{\textbf{Quantum AetherDynamics Institute (QADI)}, Alma, Illinois, USA}
\newcommand{\QADIROR}{} % e.g., \renewcommand{\QADIROR}{\href{https://ror.org/XXXXXXXXX}{https://ror.org/XXXXXXXXX}}

% -------- QMU / APM macros (external) --------
\IfFileExists{qadi_macros.tex}{\input{qadi_macros}}{}

% Optional keywords block
\newcommand{\QADIKeywords}[1]{%
  \par\smallskip\noindent\textbf{Keywords:} #1\par
}

% ---------- Compact title styling (used when \ifqadi@cover = false) ----------
\newcommand{\qadi@compacttitle}{%
  \pretitle{%
    \par\nointerlineskip\vspace*{-20pt}% Adjust top margin pull
    \begingroup
      \centering
      \includegraphics[width=1.15in]{\QADILogo}\par
      \vspace{5mm}% Space between logo and title
      \LARGE\bfseries % Added bfseries for standard bold title
  }%
  \posttitle{%
      \par
    \endgroup
    \vspace{2mm}% Space after title before author/date
  }%
}

% ---------- Cover page (used when \ifqadi@cover = true) ----------
\newcommand{\qadi@coverpage}{%
  \begin{titlepage}
  \centering
  \vspace*{10mm}
  \includegraphics[width=1.7in]{\QADILogo}

  \vspace{10mm}
  {\Large\bfseries Quantum AetherDynamics Institute (QADI)\par}

  \vspace{20mm}
  {\huge\bfseries \@title\par}

  \vspace{10mm}
  {\large \@author\par}

  \vspace{10mm}
  {\large \QADIVersion\ -- \QADIDate\par}

  \vfill
  {\small
    This article is published by the Quantum AetherDynamics Institute (QADI).\par
    It develops the Aether Physics Model (APM)
  }
  \end{titlepage}
}
% ---------- Public title command ----------
% Use \QADIMakeTitle (instead of \maketitle) in your document.
\newcommand{\QADIMakeTitle}{\maketitle}
% ---------- Title redefinition ----------
\renewcommand{\maketitle}{%
  \ifqadi@cover
    \qadi@coverpage
  \else
    \qadi@compacttitle
    \begin{center}
      {\LARGE\bfseries \@title\par}
      \vspace{6pt}
      {\large \@author\par}
      \vspace{6pt}
      {\small \QADIVersion\ -- \QADIDate\par}
      \vspace{6pt}
    \end{center}
  \fi
}

% ---------- Theorem environments ----------
\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{remark}[theorem]{Remark}
\newtheorem{example}[theorem]{Example}

% ---------- List spacing ----------
\setlist[itemize]{topsep=2pt,itemsep=2pt,parsep=0pt}
\setlist[enumerate]{topsep=2pt,itemsep=2pt,parsep=0pt}

% ---------- Bibliography defaults ----------
% Users can override as needed in their document.
\AtBeginDocument{%
  \providecommand{\bibliographystyle}[1]{}%
}

% ---------- Ledger-first guardrails (comments for authors) ----------
% A) Use only QMU ledger units in derivations: {me, λC, Fq, e^2, e_emax^2, Au, curl, volm, rson, mflx}
% B) Do NOT introduce SI units in the main text; if needed, put translation in an Appendix.
% C) Check dimensional closure with: \LedgerOne.
% D) Avoid permittivity/permeability; use distributed-charge QMU constructs.

% Keep ledger patch at end of file
\RequirePackage{qadi_ledger_patch}
% End of class
