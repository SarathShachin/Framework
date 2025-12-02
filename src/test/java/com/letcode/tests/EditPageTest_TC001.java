package com.letcode.tests;

import org.testng.Assert;
import org.testng.annotations.Test;

import com.letcode.base.BaseTest;
import com.letcode.pages.EditPage;
import com.letcode.pages.HomePage;

public class EditPageTest_TC001 extends BaseTest {

    @Test
    public void verifyEditPageElements() {

        log.info("Starting TC001 - Edit Page Validations");

        // Step 1: Navigate to Edit Page
        log.info("Navigating to Edit Page...");
        HomePage home = new HomePage(driver);
        home.openEditPage();

        EditPage edit = new EditPage(driver);

        // Step 2: Enter full name
        log.info("Entering full name...");
        edit.enterFullName("Sarath");

        // Step 3: Append country
        log.info("Appending text...");
        edit.appendCountry(" India");

        // Step 4: Clear text box
        log.info("Clearing text field...");
        edit.clearTextField();

        // Step 5: Check disabled field
        log.info("Checking disabled field...");
        Assert.assertTrue(edit.isDisabledField(), "Field should be disabled!");

        // Step 6: Check read-only field
        log.info("Checking read-only field...");
        Assert.assertTrue(edit.isReadOnlyField(), "Field should be read-only!");
        //Assert.fail("Intentionally failing TC001 for testing Screenshot & Extent Report");

        log.info("TC001 - Edit Page Test Completed Successfully");
    }
}
