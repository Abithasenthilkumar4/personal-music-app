import SwiftUI
import AVKit

struct ContentView: View {
    // State variables to track play state and current track name
    @State private var isPlaying = false
    @State private var currentTrack = "Select a Song"
    
    // Sample track database matching our Python backend list
    let tracks = ["song1.mp3", "song2.mp3", "song3.mp3"]
    
    var body: some View {
        VStack(spacing: 30) {
            // App Header Icon
            Image(systemName: "music.note.house.fill")
                .resizable()
                .frame(width: 100, height: 100)
                .foregroundColor(.blue)
                .padding(.top, 50)
            
            // Track Info Display text box
            Text(currentTrack)
                .font(.title2)
                .fontWeight(.bold)
                .padding()
            
            // Song Selection List block
            List(tracks, id: \.self) { track in
                HCenter {
                    Text(track)
                    Spacer()
                    Button(action: {
                        self.currentTrack = track
                        self.isPlaying = true
                    }) {
                        Image(systemName: "play.circle.fill")
                            .foregroundColor(.green)
                    }
                }
            }
            .frame(height: 200)
            
            // Main Play/Pause Media Control panel
            Button(action: {
                self.isPlaying.toggle()
            }) {
                Image(systemName: isPlaying ? "pause.circle.fill" : "play.circle.fill")
                    .resizable()
                    .frame(width: 80, height: 80)
                    .foregroundColor(.blue)
            }
            .padding(.bottom, 50)
        }
        .padding()
    }
}
