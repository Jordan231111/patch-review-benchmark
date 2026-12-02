# Avoid duplicate CSV extensions

Given a report base name, form its CSV export name. Some callers now pass a name already ending in .csv. Preserve the caller’s base spelling; reports may include dots in names.
