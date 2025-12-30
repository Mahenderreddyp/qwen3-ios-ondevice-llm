# Common Issues & Troubleshooting

This guide covers common problems encountered during iOS deployment and their solutions.

---

## Read-Only File System Error (Simulator)

### Symptoms
- Error message: "Read-only file system" or "Permission denied"
- Unable to copy `.pte` or `tokenizer.json` files to simulator
- Files appear to copy but don't actually save

### Cause
The iOS Simulator has a read-only filesystem in most default locations. You cannot directly copy files to arbitrary paths.

### Solution
**You must create a folder in the Files app first:**

1. Launch iOS Simulator
2. Open the **Files** app (should be in the simulator by default)
3. Navigate to **On My iPhone** (or **On My iPad**)
4. Tap the **Edit** button (top right)
5. Tap **New Folder**
6. Name it `Qwen3test` (or any name you prefer)
7. Tap **Done**

Now you can copy files to this folder:
- Drag and drop `.pte` and `tokenizer.json` into this folder
- Or use Finder to navigate to the simulator's file system and copy files there

**Alternative Method (via Terminal):**
```bash
# Find your simulator's device ID
xcrun simctl list devices | grep Booted

# Copy files to the simulator (replace DEVICE_ID)
xcrun simctl addmedia booted /path/to/qwen3_finetuned.pte
xcrun simctl addmedia booted /path/to/tokenizer.json
```

---

## App Crashes on Physical Device

### Symptoms
- App launches but crashes immediately when loading the model
- Crash log shows memory-related errors
- App works fine in simulator but crashes on device

### Cause
The model requires ~1.5-2GB of RAM during inference. iOS apps have a default memory limit that's too low for this model. You need the **Increased Memory Limit** capability.

### Solution

**Step 1: Enable Increased Memory Limit in Xcode**

1. Open your Xcode project (etLLM demo app)
2. Select your project in the Project Navigator
3. Select your app target
4. Go to the **Signing & Capabilities** tab
5. Click **+ Capability**
6. Search for and add **Increased Memory Limit**
7. This capability requires a paid Apple Developer account

**Step 2: Verify Capability is Enabled**

- The capability should appear in your target's capabilities list
- If you see a warning, you may need to:
  - Sign in with a paid Apple Developer account
  - Update your provisioning profile
  - Rebuild the app

**Step 3: Rebuild and Deploy**

1. Clean build folder (Product → Clean Build Folder, or Shift+Cmd+K)
2. Rebuild the app
3. Deploy to device again

**Note:** This capability is only available with a paid Apple Developer account ($99/year). Free accounts cannot use this feature.

---

## Export Takes a Long Time

### Symptoms
- ExecuTorch export step seems to hang
- No progress output for 10+ minutes
- Wondering if the process is stuck

### Cause
This is **expected behavior**. The ExecuTorch export process involves:
- Converting model weights
- Applying XNNPACK optimizations
- Creating KV cache structures
- Generating the optimized `.pte` file

### Solution
**Be patient!** The export typically takes:
- **5-15 minutes** on Colab T4 GPU
- **10-20 minutes** on local CPU
- **Longer** if your system is under load

**How to verify it's working:**
- Check CPU/GPU usage (should be high)
- Look for any error messages (if none, it's likely working)
- Monitor disk space (the `.pte` file grows during export)

**If it's been more than 30 minutes:**
1. Check system resources (CPU, memory, disk space)
2. Look for error messages in the output
3. Try reducing `max_context_length` or `max_seq_length` in export command
4. Restart the export process

---

## Model Fails to Load in App

### Symptoms
- App doesn't recognize the model file
- Error message about missing or invalid model
- App shows "Model not found" error

### Causes & Solutions

**1. Wrong File Location**
- **Solution:** Ensure files are in the correct folder (the one you created in Files app)
- Verify both `.pte` and `tokenizer.json` are in the same folder

**2. Incorrect File Names**
- **Solution:** Check that files are named exactly:
  - `qwen3_finetuned.pte` (or whatever name the app expects)
  - `tokenizer.json` (must be exactly this name)

**3. Corrupted Files**
- **Solution:** Re-download files from Colab
- Verify file sizes:
  - `.pte` should be ~470-500MB
  - `tokenizer.json` should be ~1-2MB

**4. Wrong Model Format**
- **Solution:** Ensure you exported with the correct ExecuTorch command
- Verify the export completed successfully
- Check that you're using the right model variant (qwen3_0_6b)

---

## Slow Inference Performance

### Symptoms
- Model generates tokens very slowly (< 10 tokens/sec)
- App feels laggy during inference
- High CPU usage but slow output

### Causes & Solutions

**1. Older Device**
- **Solution:** This is expected on older iPhones (iPhone 12 and earlier)
- The model is optimized for iPhone 13+ and newer devices
- Consider using a newer device or simulator

**2. Background Processes**
- **Solution:** Close other apps to free up CPU and memory
- Disable background app refresh for other apps
- Restart the device if needed

**3. Thermal Throttling**
- **Solution:** If device is hot, it may throttle CPU
- Let device cool down
- Remove case if present
- Use in a cooler environment

**Expected Performance:**
- iPhone 13 Pro: ~35-40 tokens/sec
- iPhone 14/15: ~40-50 tokens/sec
- iPhone 12 and older: ~20-30 tokens/sec
- Simulator: Variable, typically slower than physical device

---

## First Token Latency is High

### Symptoms
- First response takes 500ms-2 seconds
- Subsequent tokens generate quickly
- User experience feels delayed

### Cause
This is **normal behavior**. The first token requires:
- Loading model weights into memory
- Initializing KV cache
- Processing the entire prompt
- Setting up inference state

### Solution
This is expected and cannot be avoided. However, you can:
- **Pre-warm the model:** Load it when the app starts, not when user first asks
- **Show loading indicator:** Inform users that first response takes longer
- **Optimize prompt length:** Shorter prompts = faster first token

**Expected Latency:**
- First token: 200-500ms (normal)
- Subsequent tokens: ~25-30ms each (35-40 tokens/sec)

---

## App Shows "Out of Memory" Error

### Symptoms
- App crashes with memory warning
- System shows "Low Memory" notification
- Model fails to load

### Causes & Solutions

**1. Insufficient Device RAM**
- **Solution:** Ensure device has at least 3GB free RAM
- Close other apps
- Restart device to free memory
- Use a device with more RAM (iPhone 13+ recommended)

**2. Increased Memory Limit Not Enabled**
- **Solution:** See "App Crashes on Physical Device" section above
- This capability is required for the model to run

**3. Multiple Model Instances**
- **Solution:** Ensure only one model instance is loaded at a time
- Properly dispose of model when switching

---

## Files Not Appearing in Files App

### Symptoms
- Copied files don't show up in Files app
- Can't find the folder you created
- Files seem to disappear

### Solutions

**1. Refresh Files App**
- Pull down to refresh in Files app
- Close and reopen Files app
- Restart simulator/device

**2. Check Correct Location**
- Files must be in **On My iPhone** (not iCloud Drive)
- Verify you're looking in the correct folder
- Check folder name matches exactly

**3. Verify File Transfer**
- Check file sizes after copying
- Ensure transfer completed successfully
- Try copying files again

**4. Simulator-Specific**
- In simulator, you can also access files via:
  - Finder → Go → Library → Developer → CoreSimulator → Devices
  - Find your simulator device and navigate to its file system

---

## Additional Resources

If you encounter issues not covered here:

1. **Check ExecuTorch Documentation:**
   - [ExecuTorch GitHub](https://github.com/pytorch/executorch)
   - [ExecuTorch Examples](https://github.com/pytorch/executorch/tree/main/examples)

2. **Check Xcode Console:**
   - View → Debug Area → Activate Console
   - Look for error messages or warnings

3. **Check Device Logs:**
   - Window → Devices and Simulators
   - Select your device
   - View device logs for crash reports

4. **Verify Model Export:**
   - Ensure export completed without errors
   - Verify `.pte` file size is correct (~470-500MB)
   - Try re-exporting if file seems corrupted
