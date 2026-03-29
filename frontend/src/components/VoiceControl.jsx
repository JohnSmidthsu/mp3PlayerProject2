import React, { useContext, useEffect, useState, useRef } from 'react';
import { PlayerContext } from '../context/PlayerContext';

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

export default function VoiceControl() {
  const { togglePlay, isPlaying, next } = useContext(PlayerContext);
  const [isListening, setIsListening] = useState(false);
  const [isEnabled, setIsEnabled] = useState(false);
  const [lastCommand, setLastCommand] = useState('');
  const [transcript, setTranscript] = useState('');
  
  const recognitionRef = useRef(null);

  useEffect(() => {
    if (!SpeechRecognition) {
      console.warn('🚫 Speech Recognition API not supported in this browser');
      return;
    }

    if (!isEnabled) {
      console.log('🛑 Voice control disabled');
      return;
    }

    console.log('🎙️  Initializing Voice Control...');

    const startRecognition = () => {
      if (!isEnabled) {
        console.log('🛑 Voice control disabled');
        return;
      }

      try {
        // Create new recognition instance
        const recognition = new SpeechRecognition();
        recognitionRef.current = recognition;

        // Configure speech recognition
        recognition.continuous = true;
        recognition.interimResults = true;
        recognition.lang = 'en-US';
        recognition.maxAlternatives = 1;

        recognition.onstart = () => {
          console.log('✅ Speech recognition started - listening for commands...');
          setIsListening(true);
        };

        recognition.onend = () => {
          console.log('⏹️  Speech recognition ended');
          setIsListening(false);
          
          // Auto-restart if voice control is still enabled
          if (isEnabled) {
            console.log('🔄 Restarting speech recognition...');
            setTimeout(() => {
              if (isEnabled) {
                startRecognition();
              }
            }, 100);
          }
        };

        recognition.onresult = (event) => {
          let interimTranscript = '';
          let finalTranscript = '';

          for (let i = event.resultIndex; i < event.results.length; i++) {
            const transcriptText = event.results[i][0].transcript.toLowerCase();

            if (event.results[i].isFinal) {
              finalTranscript += transcriptText + ' ';
            } else {
              interimTranscript += transcriptText;
            }
          }

          if (interimTranscript) {
            setTranscript(interimTranscript);
          }
          if (finalTranscript) {
            setTranscript(finalTranscript);
            handleVoiceCommand(finalTranscript);
          }
        };

        recognition.onerror = (event) => {
          console.error('❌ Speech recognition error:', event.error);
          setIsListening(false);
          
          if (event.error === 'not-allowed') {
            console.log('🔒 Microphone permission denied');
            setIsEnabled(false);
          } else if (event.error === 'no-speech') {
            console.log('🔇 No speech detected');
          } else if (event.error === 'audio-capture') {
            console.log('🎙️ No microphone found');
            setIsEnabled(false);
          }
        };

        recognition.onaudiostart = () => {
          console.log('🎙️ Audio capture started');
        };

        recognition.onaudioend = () => {
          console.log('🔇 Audio capture ended');
        };

        recognition.onsoundstart = () => {
          console.log('🔊 Sound detected');
        };

        recognition.onsoundend = () => {
          console.log('🔇 Sound ended');
        };

        recognition.onspeechstart = () => {
          console.log('🗣️ Speech detected');
        };

        recognition.onspeechend = () => {
          console.log('🗣️ Speech ended');
        };

        // Start listening
        recognition.start();
        console.log('🎤 Starting speech recognition...');
      } catch (e) {
        console.error('❌ Failed to start speech recognition:', e.message);
        setIsListening(false);
      }
    };

    startRecognition();

    return () => {
      console.log('🛑 Cleaning up Voice Control...');
      if (recognitionRef.current) {
        try {
          recognitionRef.current.stop();
        } catch (e) {
          console.log('Cleanup error:', e.message);
        }
      }
    };
  }, [isEnabled]);

  const handleVoiceCommand = (command) => {
    const lowerCommand = command.toLowerCase().trim();
    console.log('🎯 Processing command:', lowerCommand);
    
    // Clear the transcript display after command
    setTimeout(() => setTranscript(''), 2000);
    
    // Command keywords and their actions
    const commands = {
      pause: () => {
        if (isPlaying) {
          console.log('⏸️  Executing: PAUSE');
          togglePlay();
          setLastCommand('Paused');
        } else {
          console.log('ℹ️  Already paused');
        }
      },
      play: () => {
        if (!isPlaying) {
          console.log('▶️  Executing: PLAY');
          togglePlay();
          setLastCommand('Playing');
        } else {
          console.log('ℹ️  Already playing');
        }
      },
      resume: () => {
        if (!isPlaying) {
          console.log('▶️  Executing: RESUME');
          togglePlay();
          setLastCommand('Resumed');
        } else {
          console.log('ℹ️  Already playing');
        }
      },
      unpause: () => {
        if (!isPlaying) {
          console.log('▶️  Executing: UNPAUSE');
          togglePlay();
          setLastCommand('Unpaused');
        } else {
          console.log('ℹ️  Already playing');
        }
      },
      next: () => {
        console.log('⏭️  Executing: SKIP TO NEXT');
        next();
        setLastCommand('Skipped to next');
      },
      skip: () => {
        console.log('⏭️  Executing: SKIP');
        next();
        setLastCommand('Skipped song');
      },
      'skip song': () => {
        console.log('⏭️  Executing: SKIP SONG');
        next();
        setLastCommand('Skipped song');
      },
      'next song': () => {
        console.log('⏭️  Executing: NEXT SONG');
        next();
        setLastCommand('Next song');
      },
    };

    // Check for command matches
    for (const [key, action] of Object.entries(commands)) {
      if (lowerCommand.includes(key)) {
        action();
        // Clear last command after 3 seconds
        setTimeout(() => setLastCommand(''), 3000);
        return;
      }
    }
    
    console.log('⚠️  No matching command found for:', lowerCommand);
    setLastCommand('Command not recognized');
    setTimeout(() => setLastCommand(''), 2000);
  };

  return (
    <div className="fixed bottom-24 right-6 z-[90] pointer-events-none">
      <div className="flex flex-col gap-2">
        <button
          onClick={() => setIsEnabled(!isEnabled)}
          className={`pointer-events-auto px-4 py-2 rounded-lg shadow-lg font-medium transition-all ${
            isEnabled
              ? 'bg-accent text-bg-deep hover:bg-accent/90'
              : 'bg-bg-elevated text-text-primary hover:bg-bg-elevated/80'
          }`}
        >
          {isEnabled ? '🎙️ Voice On' : '🎙️ Voice Off'}
        </button>
        
        {isListening && (
          <div className="flex items-center gap-2 bg-accent text-bg-deep px-4 py-2 rounded-lg shadow-lg animate-pulse">
            <div className="w-2 h-2 bg-bg-deep rounded-full animate-bounce"></div>
            <span className="text-sm font-medium">Listening for commands...</span>
          </div>
        )}
        {transcript && (
          <div className="bg-bg-elevated text-text-primary px-3 py-2 rounded-lg shadow-lg text-sm max-w-xs pointer-events-auto">
            <div className="text-xs text-text-muted mb-1">Voice Command:</div>
            <div className="truncate">{transcript}</div>
          </div>
        )}
        {lastCommand && (
          <div className="bg-accent/20 text-accent px-3 py-2 rounded-lg shadow-lg text-sm pointer-events-auto">
            ✓ {lastCommand}
          </div>
        )}
      </div>
    </div>
  );
}