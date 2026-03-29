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
  // Create refs to always have the latest values
  const isPlayingRef = useRef(isPlaying);
  const togglePlayRef = useRef(togglePlay);
  const nextRef = useRef(next);

  // Update refs when values change
  useEffect(() => {
    isPlayingRef.current = isPlaying;
  }, [isPlaying]);

  useEffect(() => {
    togglePlayRef.current = togglePlay;
  }, [togglePlay]);

  useEffect(() => {
    nextRef.current = next;
  }, [next]);

  const handleVoiceCommand = (command) => {
    const lowerCommand = command.toLowerCase().trim();
    console.log('🎯 Processing command:', lowerCommand);
    console.log('📊 Current isPlaying state:', isPlayingRef.current);
    
    // Clear the transcript display after command
    setTimeout(() => setTranscript(''), 2000);
    
    // Command keywords and their actions
    const commands = {
      pause: () => {
        try {
          if (isPlayingRef.current) {
            console.log('⏸️  Executing: PAUSE');
            togglePlayRef.current();
            setLastCommand('Paused');
          } else {
            console.log('ℹ️  Already paused');
            setLastCommand('Already paused');
          }
        } catch (e) {
          console.error('Error executing pause:', e);
          setLastCommand('Error pausing');
        }
      },
      play: () => {
        try {
          if (!isPlayingRef.current) {
            console.log('▶️  Executing: PLAY');
            togglePlayRef.current();
            setLastCommand('Playing');
          } else {
            console.log('ℹ️  Already playing');
            setLastCommand('Already playing');
          }
        } catch (e) {
          console.error('Error executing play:', e);
          setLastCommand('Error playing');
        }
      },
      resume: () => {
        try {
          if (!isPlayingRef.current) {
            console.log('▶️  Executing: RESUME');
            togglePlayRef.current();
            setLastCommand('Resumed');
          } else {
            console.log('ℹ️  Already playing');
            setLastCommand('Already playing');
          }
        } catch (e) {
          console.error('Error executing resume:', e);
          setLastCommand('Error resuming');
        }
      },
      unpause: () => {
        try {
          if (!isPlayingRef.current) {
            console.log('▶️  Executing: UNPAUSE');
            togglePlayRef.current();
            setLastCommand('Unpaused');
          } else {
            console.log('ℹ️  Already playing');
            setLastCommand('Already playing');
          }
        } catch (e) {
          console.error('Error executing unpause:', e);
          setLastCommand('Error unpausing');
        }
      },
      next: () => {
        try {
          console.log('⏭️  Executing: SKIP TO NEXT');
          nextRef.current();
          setLastCommand('Skipped to next');
        } catch (e) {
          console.error('Error executing next:', e);
          setLastCommand('Error skipping');
        }
      },
      skip: () => {
        try {
          console.log('⏭️  Executing: SKIP');
          nextRef.current();
          setLastCommand('Skipped song');
        } catch (e) {
          console.error('Error executing skip:', e);
          setLastCommand('Error skipping');
        }
      },
      'skip song': () => {
        try {
          console.log('⏭️  Executing: SKIP SONG');
          nextRef.current();
          setLastCommand('Skipped song');
        } catch (e) {
          console.error('Error executing skip song:', e);
          setLastCommand('Error skipping');
        }
      },
      'next song': () => {
        try {
          console.log('⏭️  Executing: NEXT SONG');
          nextRef.current();
          setLastCommand('Next song');
        } catch (e) {
          console.error('Error executing next song:', e);
          setLastCommand('Error skipping');
        }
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

  useEffect(() => {
    if (!SpeechRecognition) {
      console.warn('🚫 Speech Recognition API not supported in this browser');
      return;
    }

    if (!isEnabled) {
      console.log('🛑 Voice control disabled');
      if (recognitionRef.current) {
        try {
          recognitionRef.current.stop();
        } catch (e) {
          // Already stopped
        }
      }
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
  }, [isEnabled]); // Remove handleVoiceCommand from dependencies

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