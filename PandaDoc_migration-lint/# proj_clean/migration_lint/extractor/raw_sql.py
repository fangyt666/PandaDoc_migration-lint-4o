class RawSqlExtractor:
    NAME = 'raw_sql'

    def is_allowed_with_backward_incompatible_migration(self, path):
        return True

    def is_migration(self, path):
        return True

    def extract_sql(self, migration_path):
        return ""