from itemadapter import ItemAdapter


class QuotesScraperPipeline:
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)

        # Strip all whitespaces from strings (for fields other than 'Quote')
        field_names = adapter.field_names()

        for field in field_names:
            if field != "Quote" and "Tags":  # Skip the "Quote" field
                value = adapter.get(field)

                # Check if the value is a string and strip it
                if isinstance(value, str):
                    adapter[field] = value.strip()

        # Handle the 'Tags' field, which is a list of strings
        if "Tags" in field_names:
            tags_value = adapter.get("Tags")

            if isinstance(tags_value, list):
                # Capitalize each tag and strip any extra whitespace
                tag_list = [tag.strip().capitalize() for tag in tags_value]
                adapter["Tags"] = tag_list
            else:
                print("Warning: Tags field is not a list as expected")

        return item
