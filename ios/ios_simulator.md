# iOS Simulator Deployment Guide

This guide walks you through deploying the fine-tuned Qwen3 model to the iOS Simulator. **No paid Apple Developer account required!**

---

## Prerequisites

Before you begin, ensure you have:

- ✅ **macOS with Xcode 15+**
  - Download from Mac App Store or [developer.apple.com/xcode](https://developer.apple.com/xcode)
  - Simulator is included with Xcode (no separate installation needed)

- ✅ **ExecuTorch etLLM Demo App**
  - Clone or download from [ExecuTorch repository](https://github.com/pytorch/executorch)
  - Located in `examples/demo-apps/etLLM/`

- ✅ **Model Files**
  - `qwen3_finetuned.pte` (~470-500MB)
  - `phone_model/tokenizer.json`

- ✅ **Sufficient Disk Space**
  - Simulator needs ~5-10GB free space
  - Model files need ~500MB
  - Xcode and simulators are large

---

## Step-by-Step Deployment

### Step 1: Install and Launch Simulator

1. **Open Xcode:**
   ```bash
   open -a Xcode
   ```

2. **Launch Simulator:**
   - **Option A:** Xcode → Open Developer Tool → Simulator
   - **Option B:** Terminal: `open -a Simulator`
   - **Option C:** When you run an app, Xcode will launch simulator automatically

3. **Select iOS Version:**
   - Hardware → Device → iOS → Select iOS 15+ (recommended: latest iOS)
   - Choose iPhone model (iPhone 13 Pro or newer recommended for performance)

4. **Verify Simulator is Running:**
   - You should see the iOS home screen
   - Simulator window should be responsive

---

### Step 2: Set Up Xcode Project

1. **Open the etLLM Project:**
   ```bash
   cd /path/to/executorch/examples/demo-apps/etLLM
   open etLLM.xcodeproj  # or etLLM.xcworkspace if using CocoaPods
   ```

2. **Configure Signing (Free Account is Fine):**
   - Select your project in Project Navigator
   - Select the **etLLM** target
   - Go to **Signing & Capabilities** tab
   - Check **Automatically manage signing**
   - Select your **Team** (your Apple ID works for simulator)
   - Xcode will handle provisioning automatically

3. **Select Simulator as Destination:**
   - In Xcode toolbar, click the device selector (next to Run button)
   - Select your running simulator (e.g., "iPhone 15 Pro Simulator")
   - If no simulator is running, Xcode will launch one

---

### Step 3: Build and Run App

1. **Build the Project:**
   - Click the **Play** button (▶️) or press `Cmd+R`
   - Xcode will:
     - Build the project
     - Install the app on simulator
     - Launch the app automatically

2. **First Launch:**
   - App should launch in simulator
   - Grant any necessary permissions if prompted
   - You should see the etLLM app interface

---

### Step 4: Prepare Files in Simulator

**Important:** The iOS Simulator has a read-only filesystem in most locations. You **must** create a folder in the Files app first.

1. **Open Files App in Simulator:**
   - In simulator, find and open the **Files** app
   - If Files app is not visible, you may need to add it:
     - Simulator → Device → Manage → Add App → Files

2. **Create a Folder:**
   - In Files app, navigate to **On My iPhone** (or **On My iPad**)
   - Tap the **Edit** button (top right corner)
   - Tap **New Folder**
   - Name it `Qwen3test` (or any name you prefer)
   - Tap **Done**

3. **Verify Folder Created:**
   - You should see your new folder in **On My iPhone**
   - This folder is writable and accessible to apps

---

### Step 5: Copy Model Files to Simulator

You have several methods to copy files:

#### Method A: Drag and Drop (Easiest)

1. **Locate Files on Your Mac:**
   - Find `qwen3_finetuned.pte` and `tokenizer.json` on your Mac
   - They should be in your Downloads or project folder

2. **Drag to Simulator:**
   - Drag `qwen3_finetuned.pte` file onto the simulator window
   - Simulator will ask where to save it
   - Navigate to **On My iPhone** → **Qwen3test** folder
   - Drop the file there

3. **Repeat for tokenizer.json:**
   - Drag `tokenizer.json` to the same folder
   - Both files should now be in `Qwen3test` folder

#### Method B: Via Finder

1. **Find Simulator's File System:**
   ```bash
   # Find your simulator's device ID
   xcrun simctl list devices | grep Booted
   ```

2. **Navigate to Simulator Files:**
   - Open Finder
   - Press `Cmd+Shift+G` (Go to Folder)
   - Enter: `~/Library/Developer/CoreSimulator/Devices/`
   - Find your simulator's device folder (use the ID from step 1)
   - Navigate to: `data/Containers/Data/Application/[AppID]/Documents/`

3. **Copy Files:**
   - Copy `qwen3_finetuned.pte` and `tokenizer.json` to this location
   - Or copy to the Files app's accessible location

#### Method C: Via Terminal (Command Line)

1. **Find Simulator Device ID:**
   ```bash
   xcrun simctl list devices | grep Booted
   ```
   Note the device ID (UUID format)

2. **Add Files to Simulator:**
   ```bash
   # Add .pte file
   xcrun simctl addmedia booted /path/to/qwen3_finetuned.pte
   
   # Add tokenizer.json
   xcrun simctl addmedia booted /path/to/tokenizer.json
   ```

3. **Access Files:**
   - Files will appear in Photos app or Files app
   - Move them to your `Qwen3test` folder in Files app

#### Method D: Via Simulator Menu

1. **Use Simulator's Device Menu:**
   - Simulator → Device → Add Photos...
   - Select your files (may need to change file type filter)
   - Files will be added to simulator

---

### Step 6: Load Model in App

1. **Launch etLLM App:**
   - If not already running, launch the app in simulator
   - App should be visible in simulator window

2. **Navigate to Model Files:**
   - Use the app's file browser or file picker
   - Navigate to **On My iPhone** → **Qwen3test**
   - You should see both `qwen3_finetuned.pte` and `tokenizer.json`

3. **Load the Model:**
   - Select `qwen3_finetuned.pte`
   - App should automatically detect `tokenizer.json` in the same folder
   - Tap "Load Model" or similar button

4. **Wait for Loading:**
   - First load may take 30-60 seconds
   - You should see a loading indicator
   - Model will be cached for faster subsequent loads

5. **Verify Model is Loaded:**
   - App should show model information
   - You should be able to start chatting/inferencing
   - Try a test prompt to verify it's working

---

## Troubleshooting

### Simulator Won't Launch

- **Check Xcode Installation:** Ensure Xcode is properly installed
- **Check System Requirements:** macOS version must support Xcode version
- **Restart Xcode:** Quit and reopen Xcode
- **Reset Simulator:** Device → Erase All Content and Settings

### Files App Not Visible

- **Add Files App:** Simulator → Device → Manage → Add App → Files
- **Check iOS Version:** Files app requires iOS 11+
- **Reset Simulator:** May need to reset if app is missing

### "Read-Only File System" Error

- **Solution:** You must create a folder in Files app first (see Step 4)
- **Don't try to copy to:** `/`, `/System`, `/Applications`, etc.
- **Do copy to:** `On My iPhone` → `[Your Folder]`

### Files Don't Appear After Copying

- **Refresh Files App:** Pull down to refresh
- **Check Folder Location:** Ensure you're looking in the right folder
- **Verify File Transfer:** Check file sizes match originals
- **Restart Simulator:** Sometimes helps refresh file system

### App Crashes on Model Load

- **Check Available Memory:** Simulator may have memory limits
- **Check File Integrity:** Verify files aren't corrupted
- **Check File Names:** Must match exactly (case-sensitive)
- **View Console:** Xcode → View → Debug Area → Activate Console

### Model Loading is Very Slow

- **This is Normal:** First load takes 30-60 seconds
- **Subsequent Loads:** Should be faster due to caching
- **Check System Resources:** Ensure Mac has sufficient RAM/CPU
- **Close Other Apps:** Free up resources on your Mac

### Performance is Poor

- **Simulator is Slower:** Simulator is typically slower than physical device
- **Expected Performance:** 20-30 tokens/sec in simulator (vs 35-40 on device)
- **Check Mac Resources:** Ensure Mac has sufficient CPU/RAM
- **Use Newer Simulator:** Newer iOS versions may perform better

---

## Performance Expectations

### Simulator vs Physical Device

| Metric | Simulator | Physical Device |
|--------|-----------|-----------------|
| Tokens/sec | 20-30 | 35-40 |
| First Token | 500-1000ms | 200-500ms |
| Memory Usage | Higher (hosted) | ~1.5-2GB |
| CPU Usage | High (Mac CPU) | High (device CPU) |

### System Requirements

- **Mac RAM:** 16GB+ recommended (8GB minimum)
- **Mac Storage:** 10GB+ free space
- **macOS:** Latest version recommended
- **Xcode:** Version 15+ required

---

## Tips for Better Simulator Experience

1. **Use Appropriate Device:**
   - Choose iPhone 13 Pro or newer for better performance
   - Avoid very old device types (iPhone 8, etc.)

2. **Allocate More Resources:**
   - Close other apps on your Mac
   - Increase simulator window size for better visibility
   - Use full screen if needed

3. **Monitor Performance:**
   - Activity Monitor on Mac shows simulator resource usage
   - Xcode console shows app logs and errors

4. **Quick Testing:**
   - Simulator is great for quick iterations
   - Faster than deploying to physical device
   - No need to trust certificates or enable developer mode

5. **File Management:**
   - Keep model files organized in a dedicated folder
   - Use consistent folder names across tests
   - Document file locations for easy access

---

## Limitations of Simulator

Be aware that simulator has some limitations:

- **Performance:** Slower than physical device
- **Some Features:** Not all iOS features work in simulator
- **Battery:** Not applicable (runs on Mac)
- **Sensors:** No real sensors (camera, GPS, etc.)
- **Memory:** May have different memory behavior than device

**For production testing, always test on a physical device!**

---

## Next Steps

Once your model is running in simulator:

1. **Test Various Prompts:** Verify model quality and responses
2. **Monitor Performance:** Check token generation speed
3. **Test Edge Cases:** Try different input formats
4. **Iterate Quickly:** Simulator is great for rapid development
5. **Deploy to Device:** When ready, follow [`ios_physical_device.md`](ios_physical_device.md)

For issues not covered here, see [`common_issues.md`](common_issues.md).
