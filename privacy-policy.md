# Privacy Policy — StockiFY

**Last updated:** May 2026  
**Developer:** José Lanchas Rodríguez (Mancocraft)  
**Contact:** mancocraftdev@gmail.com

---

## Summary

StockiFY is a personal inventory app. **We do not collect, sell, or share any personal data.** All your inventory data stays on your device unless you explicitly choose to back it up.

---

## Data stored on your device

StockiFY stores the following data **locally on your device only**:

- Inventory items: names, descriptions, quantities, locations
- Photos of your items (stored in your device's private app folder)
- App settings and preferences

This data never leaves your device unless you use the backup feature.

---

## Optional cloud backup

StockiFY offers two optional backup methods, both fully under your control:

### Google Drive backup
If you choose to back up to Google Drive:
- You sign in with your own Google account
- Backups are stored in your own Google Drive, in a folder called "StockiFY Backups"
- Only the app has access to files it creates (using the `drive.file` scope)
- We have no access to your Google account or your Drive files
- You can disconnect your account at any time from the app settings

### Custom server backup
If you choose to back up to your own server:
- Backups are sent to a server address you configure yourself
- We have no access to your server or your backups
- The server software is open source: [github.com/mancocraft/stockify-server](https://github.com/mancocraft/stockify-server)

---

## Permissions

| Permission | Why it's used |
|-----------|---------------|
| `CAMERA` | Taking photos of inventory items |
| `READ_MEDIA_IMAGES` | Selecting photos from your gallery |
| `WRITE_EXTERNAL_STORAGE` | Saving backup files to Downloads (Android 8 and below) |
| `INTERNET` | Uploading/downloading backups to Google Drive or your server |
| `ACCESS_NETWORK_STATE` | Checking connectivity before sync attempts |

---

## Third-party services

StockiFY uses the following Google services, subject to Google's own privacy policies:

- **Google Sign-In** — only if you choose the Google Drive backup option
- **Google Drive API** — only if you choose the Google Drive backup option

We do not use any analytics, crash reporting, advertising, or tracking SDKs.

---

## Data deletion

To delete all your data:
1. Delete the app from your device (removes all local data)
2. If you used Google Drive backup: open Google Drive → "StockiFY Backups" folder → delete the files
3. If you used a custom server: delete the backups from your server

---

## Children's privacy

StockiFY does not knowingly collect information from children under 13.

---

## Changes to this policy

Any changes will be posted on this page with an updated date. Continued use of the app after changes constitutes acceptance.

---

## Contact

If you have questions about this privacy policy, contact: **mancocraftdev@gmail.com**
