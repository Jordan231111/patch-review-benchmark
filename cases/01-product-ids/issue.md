# Import numeric product IDs

The importer builds an inventory index from (product ID, stock) rows. The spreadsheet reader now also emits integer IDs. Store their decimal spelling as the key. Text identifiers are opaque; leading zeros are meaningful.
