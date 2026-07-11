%global tl_name tensorstyles
%global tl_revision 78864

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.1.4
Release:	%{tl_revision}.1
Summary:	A package separating the content of tensors from their forms
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/tensorstyles
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tensorstyles.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tensorstyles.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tensorstyles.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package let you display your tensors according to their order in a
generic way. This let you choose and change options of display according
to the context and the conventions you want to adopt.

