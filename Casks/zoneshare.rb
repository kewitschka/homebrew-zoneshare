cask "zoneshare" do
  version "3.0.6"
  sha256 "1fbb583ebfcac95566b9a0c88f93234cec2c1876d6f70c9db2514a1d7b9cfd2e"

  url "https://zoneshare.app/ZoneShare-#{version}.dmg"
  name "ZoneShare"
  desc "Share a specific screen area and annotate directly on it"
  homepage "https://zoneshare.app/"

  livecheck do
    url "https://zoneshare.app/"
    regex(/href=.*?ZoneShare[._-]v?(\d+(?:\.\d+)+)\.dmg/i)
  end

  depends_on macos: ">= :sonoma"

  app "ZoneShare.app"

  uninstall quit: "com.kewitschka.ZoneShare"

  zap trash: [
    "~/Library/Application Scripts/com.kewitschka.ZoneShare",
    "~/Library/Application Scripts/com.kewitschka.ZoneShare.VirtualCamera",
    "~/Library/Application Scripts/group.UX3KS56VWD.com.kewitschka.ZoneShare",
    "~/Library/Application Scripts/UX3KS56VWD.com.kewitschka.ZoneShare",
    "~/Library/Application Support/com.kewitschka.ZoneShare.revenuecat",
    "~/Library/Caches/com.kewitschka.ZoneShare",
    "~/Library/Caches/com.kewitschka.ZoneShare.revenuecat",
    "~/Library/Containers/com.kewitschka.ZoneShare",
    "~/Library/Containers/com.kewitschka.ZoneShare.VirtualCamera",
    "~/Library/Group Containers/group.UX3KS56VWD.com.kewitschka.ZoneShare",
    "~/Library/Group Containers/UX3KS56VWD.com.kewitschka.ZoneShare",
    "~/Library/HTTPStorages/com.kewitschka.ZoneShare",
    "~/Library/HTTPStorages/com.kewitschka.ZoneShare.binarycookies",
    "~/Library/Preferences/com.kewitschka.ZoneShare.plist",
    "~/Library/WebKit/com.kewitschka.ZoneShare",
  ]
end
