# django-admin-huaguo

A flat, pastel theme and a modern layout for the stock Django admin. A sidebar
app shell, filters in a dropdown, light and dark modes, and a layout that holds
up from phones to very wide screens.

- **No build step, no Tailwind, no Alpine, no JavaScript of its own.** One CSS file, a few templates, native HTML (`popover`, `<details>`).
- **No change to your `ModelAdmin` classes.** Install the app, done.
- **Customisable from `settings.py`** with CSS variables, plus your own CSS file on top.
- **Django 5.2 and 6.x**, Python 3.10+.

| Stock Django admin | With django-admin-huaguo |
| --- | --- |
| ![Stock admin](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/stock-list.jpg) | ![Huaguo admin](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/light-list.jpg) |

## Install

```sh
pip install django-admin-huaguo
```

```python
INSTALLED_APPS = [
    "admin_huaguo",          # must come before django.contrib.admin
    "django.contrib.admin",
    ...
]
```

That is all. Run `collectstatic` as usual in production.

## What it changes

| Area | What you get |
| --- | --- |
| **Shell** | Collapsible sidebar with one fold per app and a quick filter; white top bar with breadcrumbs and a user menu (native popover); round collapse handle on the sidebar edge. |
| **Dashboard** | App cards on the left, a tinted "Recent actions" panel on the right; stacks on tablets and phones. |
| **List pages** | Title with a count badge, joined search box, **Filter** button that opens the filters in a dropdown (with an active-filter dot and "Clear all filters"), striped table, flat actions bar, pill pagination. |
| **Forms** | Compact by default: single-control fields carry their label on the field's top border instead of above it. Fieldsets as cards, always one column (fields Django groups on one line are stacked), collapsible fieldsets, flat selects and inputs, styled tabular and stacked inlines, related-object icons, `filter_horizontal` widgets. |
| **Delete pages** | Summary as pills, scrollable object tree in a card, two matching buttons. Works for single and bulk delete. |
| **Auth pages** | Login, logged out, password change and done, in one centred-card style. |
| **Popups** | Add, select and delete popups without the sidebar. |
| **Dark mode** | Follows the system, and Django's own light / dark / auto toggle keeps working. |
| **Responsive** | Phone (sidebar hidden, tables scroll inside their card), tablet, laptop, and a width cap on huge screens. |

### Screenshots

Light and dark, same pages:

| Light | Dark |
| --- | --- |
| ![Dashboard](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/light-home.jpg) | ![Dashboard dark](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/dark-home.jpg) |
| ![Edit form](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/light-form.jpg) | ![Edit form dark](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/dark-form.jpg) |
| ![Inlines](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/light-inline.jpg) | ![Inlines dark](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/dark-inline.jpg) |
| ![Login](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/light-login.jpg) | ![Login dark](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/dark-login.jpg) |

Interaction states and other pages:

| Filter dropdown | User menu |
| --- | --- |
| ![Filters](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/filter-open.jpg) | ![User menu](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/user-menu.jpg) |
| **Form errors** | **Delete confirmation** |
| ![Errors](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/form-errors.jpg) | ![Delete](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/delete.jpg) |
| **History** | **A custom palette (see below)** |
| ![History](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/history.jpg) | ![Custom palette](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/custom-palette.jpg) |

Responsive: phone, tablet and a very wide screen.

![Phone and tablet](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/responsive-phone-tablet.jpg)
![Huge screen](https://raw.githubusercontent.com/gregorybarille/django-admin-huaguo/main/docs/screenshots/huge-list.jpg)

## Settings

Everything is optional. One setting, `ADMIN_HUAGUO`, a dict:

```python
ADMIN_HUAGUO = {
    "radius": "4px",                         # applies to light and dark
    "light": {"primary": "#faa2c1", "link-fg": "#a61e4d"},
    "dark": {"primary": "#c2255c"},
    "extra_css": ["myproject/admin.css"],    # static paths, loaded after the theme
}
```

| Key | Type | Default | Meaning |
| --- | --- | --- | --- |
| `<token>` (any top-level key except the three below) | CSS value | see the token table | Sets `--<token>` in both light and dark mode. |
| `light` | dict of tokens | `{}` | Tokens for light mode only (also applied when the user picks light in the toggle). |
| `dark` | dict of tokens | `{}` | Tokens for dark mode only (system dark and the toggle). |
| `extra_css` | list of static paths | `[]` | Extra stylesheets, linked after the theme so they win. |

Rules: token names are lowercase CSS variable names **without** the `--`.
Invalid names or values containing `; { } < >` raise `ImproperlyConfigured` at render time, so a bad
setting cannot inject markup. A CSP nonce in the template context (`csp_nonce`) is added to the
generated `<link>` and `<style>` tags.

### Tokens

All of Django's own admin variables work. These are the ones that matter most, with their light-mode defaults
(the full list, with dark values, is at the top of `static/admin_huaguo/theme.css`).

| Token | Default (light) | Used for |
| --- | --- | --- |
| `radius` | `6px` | Corner radius of cards, inputs and buttons. **Huaguo addition.** |
| `control-height` | `30px` | Height of inputs, selects and buttons; raise it (e.g. `36px`) for a roomier UI. **Huaguo addition.** |
| `field-width` | `380px` | Width of single-control form fields (all the same). **Huaguo addition.** |
| `bar-height` | `48px` | Height of the top bar. **Huaguo addition.** |
| `canvas` | `#f8f9fa` | Page background behind the cards. **Huaguo addition.** |
| `tint` | `#edf2ff` | Highlighted panels, summary pills. **Huaguo addition.** |
| `stripe` | `#f1f3f5` | Even table rows. **Huaguo addition.** |
| `primary` | `#91a7ff` | Accent surfaces: avatar, highlights. |
| `secondary` | `#364fc7` | Strong accent: focus rings, active states. |
| `body-bg` / `body-fg` | `#ffffff` / `#212529` | Cards and text. |
| `body-quiet-color` | `#495057` | Secondary text. |
| `link-fg` | `#364fc7` | Links. |
| `border-color` | `#7d858d` | Input borders (3:1 contrast on the canvas). |
| `hairline-color` | `#dee2e6` | Dividers and card borders. |
| `button-bg` / `button-fg` | `#dbe4ff` / `#364fc7` | Secondary buttons. |
| `default-button-bg` / `default-button-fg` | `#364fc7` / `#ffffff` | Primary buttons (Save, Add). **`-fg` is a Huaguo addition.** |
| `delete-button-bg` / `delete-button-fg` | `#ffc9c9` / `#212529` | Delete buttons. **`-fg` is a Huaguo addition.** |
| `selected-bg` | `#dbe4ff` | Selected sidebar item, hovered rows. |
| `error-fg` | `#c92a2a` | Error text. |
| `message-success-bg`, `message-info-bg`, `message-warning-bg`, `message-error-bg` | pastel | Flash messages. |
| `font-family-primary` | system UI stack | Body font. |

The palette is [Open Color](https://yeun.github.io/open-color/). Light and dark pairs are
checked for WCAG contrast: text at least 4.5:1, borders at least 3:1. If you change colours, check yours too.

### Layout helpers

| Where | Option | Effect |
| --- | --- | --- |
| `fieldsets` | `"classes": ["collapse"]` | Django's own option, rendered as a card with a caret. |

### Overridden templates

You can still override any of Django's templates, and these four keep Django's block names and the element ids its scripts use.

| Template | Why |
| --- | --- |
| `admin/base.html` | Loads the theme last, builds the user menu (replaces the `usertools` block). |
| `admin/nav_sidebar.html` | App tree with folds. Keeps the `th[scope=row] a` rows that Django's quick filter needs. |
| `admin/index.html` | Shows the sidebar on the dashboard too. |
| `admin/change_list.html` | Toolbar and the filter dropdown. |
| `admin/hg_user_menu.html` | The menu contents. Override this one to change the account links. |
| `registration/logged_out.html` | Centred card. |

## Known limits

- **User menu links:** overriding Django's `userlinks` / `welcome-msg` blocks has no effect, because the theme replaces `usertools`. Override `admin/hg_user_menu.html` instead.
- **Django 5.2:** forms keep Django's classic label-on-the-left layout and the page title block has no toolbar wrapper; everything is styled and usable but 6.x gets the full layout.
- **Browsers:** the filter and user menu use the HTML `popover` attribute (all current browsers). CSS anchor positioning is used where available, with a fixed-position fallback elsewhere.
- **Phones:** the sidebar is hidden below 768px, as in stock Django. Navigation is the dashboard and breadcrumbs. There is no mobile menu button yet.
- **Right-to-left languages** are not styled or tested.
- **Third-party admin apps** (autocomplete widgets, rich editors, import/export) get the general styling but have not been tested.

## Develop

```sh
uv venv && uv pip install -e .
cd demo
../.venv/bin/python manage.py migrate
../.venv/bin/python manage.py shell -c "import library.seed"   # admin / admin
../.venv/bin/python manage.py runserver
../.venv/bin/python manage.py test tests
```

Demo switches (environment variables, demo project only): `HUAGUO_OFF=1` shows the stock admin,
`HUAGUO_THEME_DEMO=1` applies a pink palette, `HUAGUO_AUTOLOGIN=1` logs in automatically (screenshots only, never use it elsewhere).

`demo/screenshots.py` re-takes every page at phone, tablet, laptop and huge sizes with Playwright and flags horizontal overflow.
See `CLAUDE.md` for the working notes.

## License

MIT
