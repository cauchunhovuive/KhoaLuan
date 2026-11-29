const express = require('express');
const router = express.Router();
const {
  getSessionRecommendations,
  getMLHealth,
} = require('../controllers/mlController');

// Public endpoints
router.post('/session/recommend', getSessionRecommendations);
router.get('/health', getMLHealth);

module.exports = router;
