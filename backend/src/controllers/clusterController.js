const { prisma } = require('../config/database');
const AppError = require('../utils/AppError');
const asyncHandler = require('../utils/asyncHandler');

// @desc    Get all clusters
// @route   GET /api/clusters
const getClusters = asyncHandler(async (req, res) => {
  const clusters = await prisma.cluster.findMany({
    include: {
      _count: { select: { users: true } },
      clusterRules: { orderBy: { priority: 'asc' } },
    },
    orderBy: { name: 'asc' },
  });

  res.json({ success: true, data: clusters });
});

// @desc    Get cluster by ID
// @route   GET /api/clusters/:id
const getCluster = asyncHandler(async (req, res) => {
  const { id } = req.params;
  const cluster = await prisma.cluster.findUnique({
    where: { id },
    include: {
      clusterRules: { orderBy: { priority: 'asc' } },
      users: {
        select: { id: true, name: true, email: true, totalSpent: true, orderCount: true },
        orderBy: { totalSpent: 'desc' },
        take: 20,
      },
    },
  });

  if (!cluster) throw new AppError('Nhóm khách hàng không tồn tại', 404);
  res.json({ success: true, data: cluster });
});

// @desc    Create cluster (Admin)
// @route   POST /api/clusters
const createCluster = asyncHandler(async (req, res) => {
  const { name, description, color, rules } = req.body;

  const cluster = await prisma.cluster.create({
    data: {
      name,
      description,
      color,
      clusterRules: rules ? {
        create: rules.map((rule, index) => ({
          metricName: rule.metricName,
          minValue: rule.minValue,
          maxValue: rule.maxValue,
          priority: index,
        })),
      } : undefined,
    },
    include: { clusterRules: true },
  });

  res.status(201).json({ success: true, data: cluster });
});

// @desc    Update cluster (Admin)
// @route   PUT /api/clusters/:id
const updateCluster = asyncHandler(async (req, res) => {
  const { id } = req.params;
  const { name, description, color } = req.body;

  const data = {};
  if (name) data.name = name;
  if (description !== undefined) data.description = description;
  if (color) data.color = color;

  const cluster = await prisma.cluster.update({
    where: { id },
    data,
    include: { clusterRules: true },
  });

  res.json({ success: true, data: cluster });
});

// @desc    Delete cluster (Admin)
// @route   DELETE /api/clusters/:id
const deleteCluster = asyncHandler(async (req, res) => {
  const { id } = req.params;
  await prisma.clusterRule.deleteMany({ where: { clusterId: id } });
  await prisma.cluster.delete({ where: { id } });
  res.json({ success: true, message: 'Nhóm khách hàng đã được xóa' });
});

// @desc    Get cluster statistics (without ML profiles)
// @route   GET /api/clusters/stats
const getClusterStats = asyncHandler(async (req, res) => {
  const clusters = await prisma.cluster.findMany({
    include: {
      _count: { select: { users: true } },
    },
  });

  const totalUsers = clusters.reduce((sum, c) => sum + c._count.users, 0);

  const stats = clusters.map((c, idx) => {
    return {
      id: c.id,
      name: c.name,
      color: c.color,
      description: '',
      userCount: c._count.users,
      percentage: totalUsers ? ((c._count.users / totalUsers) * 100).toFixed(1) : 0,
      rfmProfile: null,
    };
  });

  res.json({ success: true, data: { clusters: stats, totalUsers, mlConnected: false } });
});

module.exports = { getClusters, getCluster, createCluster, updateCluster, deleteCluster, getClusterStats };