import re

from django import template
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.templatetags.static import static
from django.utils.html import format_html, format_html_join
from django.utils.safestring import mark_safe

register = template.Library()

NAME = re.compile(r"^[a-z][a-z0-9-]*$")
UNSAFE = re.compile(r"[;{}<>]")


def _declarations(tokens):
    out = []
    for name, value in tokens.items():
        if not NAME.match(name) or UNSAFE.search(str(value)):
            raise ImproperlyConfigured(f"ADMIN_HUAGUO: invalid token {name!r}: {value!r}")
        out.append(f"--{name}:{value};")
    return "".join(out)


def build_css(config):
    """Turn the ADMIN_HUAGUO setting into CSS variable overrides."""
    both = _declarations(
        {k: v for k, v in config.items() if k not in ("light", "dark", "extra_css")}
    )
    light = _declarations(config.get("light", {}))
    dark = _declarations(config.get("dark", {}))
    css = ""
    if both:
        # [data-theme] too, so these beat the theme's own light/dark blocks when the user picks a mode in the toggle.
        css += f"html:root,html:root[data-theme]{{{both}}}"
    # Same selectors Django uses, so the admin's light/dark/auto toggle keeps working.
    for mode, decl in (("light", light), ("dark", dark)):
        if decl:
            css += (
                f"@media (prefers-color-scheme:{mode}){{html:root{{{decl}}}}}"
                f'html:root[data-theme="{mode}"]{{{decl}}}'
            )
    return css


@register.simple_tag(takes_context=True)
def huaguo_nonce(context):
    """` nonce="..."` when a CSP nonce is in the context. Django 6 has csp_nonce_attr; 5.2 does not."""
    nonce = context.get("csp_nonce")
    return format_html(' nonce="{}"', nonce) if nonce else ""


@register.simple_tag(takes_context=True)
def huaguo_head(context):
    config = getattr(settings, "ADMIN_HUAGUO", {})
    extra_css = config.get("extra_css", [])
    if isinstance(extra_css, str):
        raise ImproperlyConfigured('ADMIN_HUAGUO["extra_css"] must be a list of static paths, not a string.')
    nonce_attr = huaguo_nonce(context)
    link = '<link rel="stylesheet" href="{}"{}>'
    css = build_css(config)
    return format_html(
        "{}{}{}",
        format_html(link, static("admin_huaguo/theme.css"), nonce_attr),
        # build_css rejects anything that could close the <style> element.
        format_html("<style{}>{}</style>", nonce_attr, mark_safe(css)) if css else "",
        format_html_join(
            "", link, ((static(p), nonce_attr) for p in extra_css)
        ),
    )
