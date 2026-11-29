/**
 * ML Service Client
 * Proxies requests to the Python ML microservice (FastAPI)
 * Provides fallback logic when ML service is unavailable
 */

const ML_SERVICE_URL = process.env.ML_SERVICE_URL || 'http://localhost:8000';
const REQUEST_TIMEOUT = 180000; // 180s timeout (session train cần >60s)

const logger = require('../config/logger');

/**
 * Generic request to ML service with timeout and error handling
 */
async function callML(endpoint, method = 'GET', body = null) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), REQUEST_TIMEOUT);

  try {
    const options = {
      method,
      signal: controller.signal,
      headers: { 'Content-Type': 'application/json' },
    };
    if (body) options.body = JSON.stringify(body);

    const response = await fetch(`${ML_SERVICE_URL}${endpoint}`, options);
    const data = await response.json();
    return data;
  } catch (error) {
    if (error.name === 'AbortError') {
      logger.warn(`ML Service timeout: ${endpoint}`);
    } else {
      logger.warn(`ML Service error: ${endpoint} - ${error.message}`);
    }
    return { success: false, error: error.message };
  } finally {
    clearTimeout(timeout);
  }
}

/**
 * Check if ML service is healthy
 */
async function checkHealth() {
  const result = await callML('/health');
  return result?.status === 'ok';
}

/**
 * Get ML service info (available models, versions)
 */
async function getServiceInfo() {
  return callML('/info');
}

module.exports = {
  checkHealth,
  getServiceInfo,
  callML,
};
