"""Monochrome Lucide line icons (16px / 18px, stroke-width 1.5) and flat NovaAgent brand mark."""

_BASE_ATTRS = (
    'xmlns="http://www.w3.org/2000/svg" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" '
    'aria-hidden="true"'
)

ICONS = {
    "dashboard": '<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',
    "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    "coding": '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "rag": '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"/>',
    "images": '<rect width="18" height="18" x="3" y="3" rx="2" ry="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>',
    "settings": '<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/>',
    "credits": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
    "messages": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "files": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "billing": '<rect width="20" height="14" x="2" y="5" rx="2"/><line x1="2" x2="22" y1="10" y2="10"/>',
    "upload": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" x2="12" y1="3" y2="15"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>',
    "arrow_right": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
}


def lucide(name: str, size: int = 16, cls: str = "") -> str:
    """Return an inline monochrome Lucide SVG icon."""
    body = ICONS.get(name, ICONS["dashboard"])
    class_attr = f' class="{cls}"' if cls else ""
    return f'<svg {_BASE_ATTRS} width="{size}" height="{size}" viewBox="0 0 24 24"{class_attr}>{body}</svg>'


def nova_brand_html(compact: bool = False) -> str:
    """Flat geometric N mark with a single 4px steel-cobalt live dot and wordmark."""
    mark_size = 24 if compact else 28
    word_size = "16px" if compact else "17px"
    return (
        '<div class="nova-brand">'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{mark_size}" height="{mark_size}" viewBox="0 0 28 28" fill="none" aria-hidden="true">'
        '<rect x="1" y="1" width="26" height="26" rx="7" fill="#19191B" stroke="rgba(237,237,237,0.14)" stroke-width="1"/>'
        '<path d="M8.5 20V8L19.5 20V8" stroke="#EDEDED" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="21.5" cy="6.5" r="2" fill="#3B82F6"/>'
        '</svg>'
        f'<span class="nova-brand-wordmark" style="font-size:{word_size};">NovaAgent</span>'
        '</div>'
    )
