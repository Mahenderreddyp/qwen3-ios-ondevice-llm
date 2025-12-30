# Physical iPhone Deployment Guide

This guide walks you through deploying the fine-tuned Qwen3 model to a physical iPhone device.

---

## Prerequisites

Before you begin, ensure you have:

- ✅ **Paid Apple Developer Account** ($99/year)
  - Free accounts cannot use the "Increased Memory Limit" capability required for this model
  - Sign up at [developer.apple.com](https://developer.apple.com)
  
- ✅ **macOS with Xcode 15+**
  - Download from Mac App Store or [developer.apple.com/xcode](https://developer.apple.com/xcode)
  - Xcode 15+ is required for latest iOS SDK features

- ✅ **iPhone with iOS 15+**
  - iPhone 13 or newer recommended for best performance
  - iPhone 12 may work but with slower performance
  - Older devices may have memory constraints

- ✅ **USB Cable**
  - Lightning or USB-C cable to connect iPhone to Mac
  - For wireless deployment, iPhone and Mac must be on same Wi-Fi network

- ✅ **ExecuTorch etLLM Demo App**
  - Clone or download from [ExecuTorch repository](https://github.com/pytorch/executorch)
  - Located in `examples/demo-apps/etLLM/`

- ✅ **Model Files**
  - `qwen3_finetuned.pte` (~470-500MB)
  - `phone_model/tokenizer.json`

---

## Step-by-Step Deployment

### Step 1: Enable Developer Mode on iPhone

**iOS 16+ requires Developer Mode to be explicitly enabled:**

1. On your iPhone, go to **Settings** → **Privacy & Security**
2. Scroll down to find **Developer Mode**
3. Toggle **Developer Mode** to ON
4. iPhone will restart (this is normal)
5. After restart, you'll see a prompt asking to enable Developer Mode
6. Tap **Turn On** and enter your passcode
7. iPhone will restart again

**Note:** If you don't see Developer Mode option:
- You may need to connect your iPhone to Xcode first
- Or your iOS version may be older (iOS 15 and below don't require this)

---

### Step 2: Set Up Xcode Project

1. **Open the etLLM Project:**
   ```bash
   cd /path/to/executorch/examples/demo-apps/etLLM
   open etLLM.xcodeproj  # or etLLM.xcworkspace if using CocoaPods
   ```

2. **Configure Signing:**
   - Select your project in Project Navigator
   - Select the **etLLM** target
   - Go to **Signing & Capabilities** tab
   - Check **Automatically manage signing**
   - Select your **Team** (your Apple Developer account)
   - Xcode will generate a provisioning profile automatically

3. **Add Increased Memory Limit Capability:**
   - Still in **Signing & Capabilities** tab
   - Click **+ Capability** button
   - Search for **Increased Memory Limit**
   - Add it to your target
   - This capability is **required** for the model to run (needs ~1.5-2GB RAM)

4. **Verify Bundle Identifier:**
   - Ensure Bundle Identifier is unique (e.g., `com.yourname.etLLM`)
   - Change it if needed to avoid conflicts

---

### Step 3: Connect iPhone to Mac

1. **Connect via USB:**
   - Plug iPhone into Mac using USB cable
   - Unlock iPhone and tap **Trust This Computer** if prompted
   - Enter iPhone passcode if requested

2. **Select Device in Xcode:**
   - In Xcode toolbar, click the device selector (next to the Run button)
   - Select your iPhone from the list
   - If device shows as "Unavailable", you may need to:
     - Update iOS on iPhone
     - Update Xcode
     - Trust the computer on iPhone

3. **Verify Connection:**
   - Xcode should show your device name and iOS version
   - Device status should be "Ready" or "Preparing"

---

### Step 4: Build and Deploy App

1. **Select Your Device:**
   - In Xcode toolbar, ensure your iPhone is selected as the run destination

2. **Build the App:**
   - Click the **Play** button (▶️) or press `Cmd+R`
   - Xcode will:
     - Build the project
     - Install the app on your iPhone
     - Launch the app automatically

3. **First Launch:**
   - On iPhone, you may see "Untrusted Developer" message
   - Go to **Settings** → **General** → **VPN & Device Management**
   - Tap your developer account
   - Tap **Trust [Your Name]**
   - Tap **Trust** to confirm
   - Return to the app and launch it

---

### Step 5: Transfer Model Files to iPhone

You have several options to transfer the model files:

#### Option A: Via Finder (Recommended)

1. **Connect iPhone to Mac** (if not already connected)

2. **Open Finder:**
   - Your iPhone should appear in Finder sidebar under "Locations"
   - If not visible, check Finder preferences → Sidebar

3. **Access iPhone Files:**
   - Click on your iPhone in Finder
   - Go to **Files** tab
   - You should see the etLLM app listed

4. **Copy Files:**
   - Drag and drop `qwen3_finetuned.pte` into the etLLM app's file area
   - Drag and drop `tokenizer.json` into the same area
   - Files will sync to your iPhone

5. **Verify in App:**
   - Open the etLLM app on iPhone
   - Check that files are accessible (app should show them in file browser)

#### Option B: Via Xcode Device Window

1. **Open Devices Window:**
   - In Xcode: **Window** → **Devices and Simulators**
   - Select your iPhone

2. **Access App Container:**
   - Select **etLLM** app from the list
   - Click **Download Container...** (optional, for backup)
   - Click the gear icon → **Show Container**

3. **Copy Files:**
   - Navigate to the app's Documents or appropriate folder
   - Copy `qwen3_finetuned.pte` and `tokenizer.json` into this folder

#### Option C: Via AirDrop (if files are small enough)

1. **Enable AirDrop on both devices:**
   - Mac: Finder → AirDrop
   - iPhone: Control Center → AirDrop

2. **Send Files:**
   - Right-click files on Mac → Share → AirDrop
   - Select your iPhone
   - Accept on iPhone and save to Files app
   - Move files to the etLLM app folder in Files app

#### Option D: Via Files App (if using iCloud)

1. **Upload to iCloud:**
   - Upload files to iCloud Drive from Mac
   - Or use iCloud.com

2. **Download on iPhone:**
   - Open Files app on iPhone
   - Navigate to iCloud Drive
   - Copy files to **On My iPhone** → etLLM folder

---

### Step 6: Load Model in App

1. **Launch etLLM App:**
   - Open the app on your iPhone
   - Grant any necessary permissions (files, etc.)

2. **Navigate to Model Files:**
   - Use the app's file browser to locate your model files
   - Files should be in the app's container or Documents folder
   - Or use the Files app integration if the app supports it

3. **Load the Model:**
   - Select `qwen3_finetuned.pte`
   - App should automatically detect `tokenizer.json` in the same location
   - Tap "Load Model" or similar button

4. **Wait for Loading:**
   - First load may take 30-60 seconds
   - You should see a loading indicator
   - Model will be cached for faster subsequent loads

5. **Verify Model is Loaded:**
   - App should show model information (size, parameters, etc.)
   - You should be able to start chatting/inferencing

---

## Troubleshooting

### Device Not Appearing in Xcode

- **Check USB connection:** Try different cable or port
- **Trust computer:** Unlock iPhone and trust the computer
- **Update software:** Update iOS and/or Xcode
- **Restart:** Restart both iPhone and Mac

### "Untrusted Developer" Error

- Go to Settings → General → VPN & Device Management
- Trust your developer certificate
- Restart the app

### App Crashes on Launch

- **Check Increased Memory Limit:** Must be enabled (see Step 2)
- **Check device compatibility:** iPhone 13+ recommended
- **Check available memory:** Close other apps, restart device
- **View crash logs:** Window → Devices and Simulators → View device logs

### Files Not Found in App

- **Verify file location:** Check where app expects files
- **Check file names:** Must match exactly (case-sensitive)
- **Re-transfer files:** Try copying files again
- **Check app permissions:** Ensure app has file access permission

### Model Loading Fails

- **Verify file integrity:** Re-download from Colab if needed
- **Check file sizes:** `.pte` should be ~470-500MB
- **Check available storage:** iPhone needs sufficient free space
- **View console logs:** Check Xcode console for error messages

---

## Performance Expectations

### Device-Specific Performance

| Device | Tokens/sec | First Token Latency | Notes |
|--------|------------|---------------------|-------|
| iPhone 15 Pro | 45-50 | 200-300ms | Best performance |
| iPhone 14 Pro | 40-45 | 250-350ms | Excellent |
| iPhone 13 Pro | 35-40 | 300-400ms | Good (tested) |
| iPhone 12 | 25-30 | 400-500ms | Acceptable |
| iPhone 11 | 20-25 | 500-700ms | May struggle |

### Memory Usage

- **Peak RAM:** ~1.5-2GB during inference
- **Model size:** ~470-500MB on disk
- **Cache:** Model cached after first load (~500MB)

### Battery Impact

- **Active inference:** High CPU usage = significant battery drain
- **Idle:** Minimal battery impact when model not in use
- **Recommendation:** Use while charging for extended sessions

---

## Wireless Deployment (Optional)

For wireless deployment (no USB cable needed):

1. **Connect iPhone and Mac to same Wi-Fi network**

2. **Enable Wireless Debugging:**
   - Connect iPhone via USB first
   - In Xcode: Window → Devices and Simulators
   - Select your iPhone
   - Check **Connect via network**
   - Disconnect USB cable

3. **Future Deployments:**
   - iPhone will appear in Xcode device list over Wi-Fi
   - Deploy wirelessly (slower than USB but convenient)

---

## Additional Tips

- **Keep Xcode Updated:** Latest versions have better device support
- **Keep iOS Updated:** Newer iOS versions may have performance improvements
- **Monitor Device Temperature:** Model is CPU-intensive; device may get warm
- **Use Low Power Mode Sparingly:** May throttle performance significantly
- **Close Background Apps:** Free up memory for better performance

---

## Next Steps

Once your model is running on iPhone:

1. **Test Inference:** Try various prompts to verify quality
2. **Monitor Performance:** Check token generation speed
3. **Optimize Prompts:** Experiment with different prompt formats
4. **Customize App:** Modify the etLLM app for your use case
5. **Share Results:** Document your deployment experience

For issues not covered here, see [`common_issues.md`](common_issues.md).
