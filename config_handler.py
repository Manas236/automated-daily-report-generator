import json
import os

class ConfigHandler:
    """
    Handles loading and accessing configuration settings from a JSON file.
    """

    def __init__(self, config_path="config.json"):
        """
        Initializes the ConfigHandler.

        Args:
            config_path (str): The path to the configuration JSON file.
                               Defaults to "config.json".
        """
        self.config_path = config_path
        self.config = self._load_config()

    def _load_config(self):
        """
        Loads the configuration from the JSON file.

        Returns:
            dict: A dictionary containing the loaded configuration.
                  Returns an empty dictionary if the file is not found or invalid JSON.
        """
        if not os.path.exists(self.config_path):
            print(f"Configuration file not found at: {self.config_path}")
            return {}
        try:
            with open(self.config_path, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            print(f"Error decoding JSON from {self.config_path}. Please check the file format.")
            return {}
        except Exception as e:
            print(f"An unexpected error occurred while loading configuration: {e}")
            return {}

    def get_setting(self, key, default=None):
        """
        Retrieves a specific configuration setting.

        Args:
            key (str): The key of the setting to retrieve.
            default: The default value to return if the key is not found.

        Returns:
            The value of the configuration setting, or the default value if not found.
        """
        return self.config.get(key, default)

    def get_data_sources(self):
        """
        Retrieves the data source configurations.

        Returns:
            dict: A dictionary of data source configurations, or an empty dictionary if not found.
        """
        return self.get_setting("data_sources", {})

    def get_report_settings(self):
        """
        Retrieves the report generation settings.

        Returns:
            dict: A dictionary of report settings, or an empty dictionary if not found.
        """
        return self.get_setting("report_settings", {})

    def get_email_settings(self):
        """
        Retrieves the email sending configurations.

        Returns:
            dict: A dictionary of email settings, or an empty dictionary if not found.
        """
        return self.get_setting("email_settings", {})

    def save_config(self, new_config_data):
        """
        Saves new configuration data to the JSON file.

        Args:
            new_config_data (dict): A dictionary containing the configuration data to save.
        """
        try:
            with open(self.config_path, 'w') as f:
                json.dump(new_config_data, f, indent=4)
            self.config = new_config_data  # Update internal state
            print(f"Configuration saved to {self.config_path}")
        except Exception as e:
            print(f"An error occurred while saving configuration: {e}")

    def update_setting(self, key, value):
        """
        Updates a specific setting in the configuration and saves it.

        Args:
            key (str): The key of the setting to update.
            value: The new value for the setting.
        """
        self.config[key] = value
        self.save_config(self.config)

if __name__ == '__main__':
    # Example Usage:

    # 1. Create a dummy config.json for testing if it doesn't exist
    default_config = {
        "data_sources": {
            "csv": {
                "path": "data/sales.csv",
                "columns": ["product", "quantity", "revenue"]
            },
            "web": {
                "url": "http://example.com/news",
                "selector": "h2.headline"
            },
            "sqlite": {
                "db_path": "data/project_progress.db",
                "query": "SELECT task_name, status FROM tasks WHERE completed = 0;"
            }
        },
        "report_settings": {
            "output_dir": "reports",
            "file_format": "md",
            "title": "Daily Automated Report"
        },
        "email_settings": {
            "enabled": False,
            "sender_email": "your_email@example.com",
            "sender_password": "your_app_password",
            "receiver_email": "recipient@example.com",
            "smtp_server": "smtp.example.com",
            "smtp_port": 587
        }
    }
    if not os.path.exists("config.json"):
        with open("config.json", "w") as f:
            json.dump(default_config, f, indent=4)
        print("Created a sample config.json for demonstration.")

    # 2. Instantiate the ConfigHandler
    config_handler = ConfigHandler("config.json")

    # 3. Access configuration settings
    print("\n--- Accessing Configuration ---")
    csv_config = config_handler.get_data_sources().get("csv")
    print(f"CSV Data Source Path: {csv_config.get('path') if csv_config else 'N/A'}")

    report_output_dir = config_handler.get_report_settings().get("output_dir")
    print(f"Report Output Directory: {report_output_dir}")

    email_enabled = config_handler.get_email_settings().get("enabled")
    print(f"Email enabled: {email_enabled}")

    # 4. Get a specific setting with a default value
    report_title = config_handler.get_setting("report_settings", {}).get("title", "Default Report Title")
    print(f"Report Title: {report_title}")

    # 5. Update a setting and save
    print("\n--- Updating and Saving Configuration ---")
    config_handler.update_setting("report_settings", {
        **config_handler.get_report_settings(),
        "output_dir": "generated_reports"
    })
    updated_output_dir = config_handler.get_report_settings().get("output_dir")
    print(f"Updated Report Output Directory: {updated_output_dir}")

    # 6. Demonstrate saving a new configuration structure
    print("\n--- Saving New Configuration Structure ---")
    new_data = {
        "new_section": {"key1": "value1", "key2": 123},
        "report_settings": {
            "output_dir": "final_reports",
            "file_format": "txt"
        }
    }
    config_handler.save_config(new_data)
    print(f"New Config Setting 'key1': {config_handler.get_setting('new_section', {}).get('key1')}")
    print(f"Updated Report Output Directory after save_config: {config_handler.get_report_settings().get('output_dir')}")