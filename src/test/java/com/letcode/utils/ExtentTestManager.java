package com.letcode.utils;

import com.aventstack.extentreports.ExtentTest;

import listeners.ExtentReportListener;

public class ExtentTestManager {

    private static ThreadLocal<ExtentTest> test = new ThreadLocal<>();

    public static void startTest(String testName) {
        ExtentTest extentTest = ExtentReportListener.extent.createTest(testName);
        test.set(extentTest);
    }

    public static ExtentTest getTest() {
        return test.get();
    }
}
