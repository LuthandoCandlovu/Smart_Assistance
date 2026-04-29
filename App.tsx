import React, { useState, useEffect } from 'react';
import {
  SafeAreaView,
  Text,
  TextInput,
  Button,
  StyleSheet,
  ScrollView,
  ActivityIndicator,
} from 'react-native';
import Voice from 'react-native-voice';
import axios from 'axios';

const App = () => {
  const [recognizedText, setRecognizedText] = useState('');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);
  const [isListening, setIsListening] = useState(false);

  useEffect(() => {
    Voice.onSpeechResults = onSpeechResults;
    Voice.onSpeechError = onSpeechError;
    return () => {
      Voice.destroy().then(Voice.removeAllListeners);
    };
  }, []);

  const onSpeechResults = (e: any) => {
    const text = e.value[0];
    setRecognizedText(text);
    sendToBackend(text);
  };

  const onSpeechError = (e: any) => {
    console.warn(e);
    setLoading(false);
    setIsListening(false);
  };

  const startListening = async () => {
    setLoading(true);
    setIsListening(true);
    try {
      await Voice.start('en-US');
    } catch (err) {
      console.error(err);
      setLoading(false);
      setIsListening(false);
    }
  };

  const sendToBackend = async (text: string) => {
    try {
      const res = await axios.post('http://10.0.2.2:8000/command', { text });
      setResponse(res.data.reply);
    } catch (err) {
      setResponse('Error connecting to assistant.');
    }
    setLoading(false);
    setIsListening(false);
  };

  return (
    <SafeAreaView style={styles.container}>
      <Text style={styles.title}>AI Smart Assistant</Text>
      <Text style={styles.subtitle}>Say: "Hey Luthando..."</Text>
      <Button
        title={isListening ? 'Listening...' : 'Tap & Speak'}
        onPress={startListening}
        disabled={loading}
      />
      {loading && <ActivityIndicator size="large" style={styles.loader} />}
      <Text style={styles.label}>You said:</Text>
      <Text style={styles.text}>{recognizedText || '—'}</Text>
      <Text style={styles.label}>Assistant replies:</Text>
      <Text style={styles.text}>{response || '—'}</Text>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, backgroundColor: '#f5f5f5' },
  title: { fontSize: 24, fontWeight: 'bold', textAlign: 'center', marginVertical: 20 },
  subtitle: { fontSize: 16, textAlign: 'center', marginBottom: 20, color: '#555' },
  loader: { marginVertical: 20 },
  label: { fontWeight: 'bold', marginTop: 20, fontSize: 16 },
  text: { fontSize: 16, marginTop: 5, padding: 10, backgroundColor: '#fff', borderRadius: 8 },
});

export default App;
