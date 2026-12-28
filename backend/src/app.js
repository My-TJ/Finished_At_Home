import express from 'express';
import {errorHandler} from './errors.js';
export const app = express();

app.use(express.json());
app.use(express.urlencoded({extended: false}));

app.get('/health', (req, res) =>res.json({ok: true}));
app.use(errorHandler);