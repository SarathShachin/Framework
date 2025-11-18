package com.letcode.utils;

import java.io.FileInputStream;
import java.io.IOException;
import java.util.Properties;

public class ConfigReader {

    private static Properties prop;

    static {
        try {
            FileInputStream file = new FileInputStream("./config/config.properties");
            prop = new Properties();
            prop.load(file);
        } catch (IOException e) {
            throw new RuntimeException("Unable to load config.properties: " + e.getMessage());
        }
    }

    // Generic method (best practice)
    public String getProperty(String key) {
        return prop.getProperty(key);
    }

    // Convenience methods (optional)
    public static String getUrl() {
        return prop.getProperty("url");
    }

    public static String getBrowser() {
        return prop.getProperty("browser");
    }
}
