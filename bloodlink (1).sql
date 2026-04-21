-- phpMyAdmin SQL Dump
-- version 5.1.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Mar 21, 2025 at 06:48 AM
-- Server version: 5.7.36
-- PHP Version: 7.4.26

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `bloodlink`
--

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_bloodgrp`
--

DROP TABLE IF EXISTS `adminapp_tbl_bloodgrp`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_bloodgrp` (
  `bloodgrp_id` int(11) NOT NULL AUTO_INCREMENT,
  `bloodgrp` varchar(25) NOT NULL,
  PRIMARY KEY (`bloodgrp_id`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_bloodgrp`
--

INSERT INTO `adminapp_tbl_bloodgrp` (`bloodgrp_id`, `bloodgrp`) VALUES
(1, 'O +ve'),
(2, 'O -ve'),
(3, 'A +ve'),
(4, 'A -ve'),
(5, 'B +ve'),
(6, 'B -ve'),
(7, 'AB +ve'),
(8, 'AB -ve');

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_componenet`
--

DROP TABLE IF EXISTS `adminapp_tbl_componenet`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_componenet` (
  `component_id` int(11) NOT NULL AUTO_INCREMENT,
  `component` varchar(25) NOT NULL,
  PRIMARY KEY (`component_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_componenet`
--

INSERT INTO `adminapp_tbl_componenet` (`component_id`, `component`) VALUES
(1, 'plateletes'),
(2, 'blood');

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_district`
--

DROP TABLE IF EXISTS `adminapp_tbl_district`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_district` (
  `district_id` int(11) NOT NULL AUTO_INCREMENT,
  `districtname` varchar(25) NOT NULL,
  PRIMARY KEY (`district_id`)
) ENGINE=MyISAM AUTO_INCREMENT=6 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_district`
--

INSERT INTO `adminapp_tbl_district` (`district_id`, `districtname`) VALUES
(1, 'Kottayam '),
(2, 'Idukki'),
(3, 'Wayanad'),
(4, 'Kollam'),
(5, 'Palakad');

-- --------------------------------------------------------

--
-- Table structure for table `adminapp_tbl_location`
--

DROP TABLE IF EXISTS `adminapp_tbl_location`;
CREATE TABLE IF NOT EXISTS `adminapp_tbl_location` (
  `location_id` int(11) NOT NULL AUTO_INCREMENT,
  `locationname` varchar(25) NOT NULL,
  `district_id_id` int(11) NOT NULL,
  PRIMARY KEY (`location_id`),
  KEY `adminapp_tbl_location_district_id_id_58524211` (`district_id_id`)
) ENGINE=MyISAM AUTO_INCREMENT=7 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `adminapp_tbl_location`
--

INSERT INTO `adminapp_tbl_location` (`location_id`, `locationname`, `district_id_id`) VALUES
(1, 'Pala', 1),
(2, 'Cheganasery', 1),
(3, 'Thodupuzha', 2),
(4, 'Vazhitala', 2),
(5, 'Mananthavady ', 3),
(6, 'Nenmara', 5);

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE IF NOT EXISTS `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE IF NOT EXISTS `auth_group_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissions_group_id_b120cbf9` (`group_id`),
  KEY `auth_group_permissions_permission_id_84c5c92e` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE IF NOT EXISTS `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  KEY `auth_permission_content_type_id_2f476e4b` (`content_type_id`)
) ENGINE=MyISAM AUTO_INCREMENT=65 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add tbl_bloodgrp', 7, 'add_tbl_bloodgrp'),
(26, 'Can change tbl_bloodgrp', 7, 'change_tbl_bloodgrp'),
(27, 'Can delete tbl_bloodgrp', 7, 'delete_tbl_bloodgrp'),
(28, 'Can view tbl_bloodgrp', 7, 'view_tbl_bloodgrp'),
(29, 'Can add tbl_componenet', 8, 'add_tbl_componenet'),
(30, 'Can change tbl_componenet', 8, 'change_tbl_componenet'),
(31, 'Can delete tbl_componenet', 8, 'delete_tbl_componenet'),
(32, 'Can view tbl_componenet', 8, 'view_tbl_componenet'),
(33, 'Can add tbl_district', 9, 'add_tbl_district'),
(34, 'Can change tbl_district', 9, 'change_tbl_district'),
(35, 'Can delete tbl_district', 9, 'delete_tbl_district'),
(36, 'Can view tbl_district', 9, 'view_tbl_district'),
(37, 'Can add tbl_location', 10, 'add_tbl_location'),
(38, 'Can change tbl_location', 10, 'change_tbl_location'),
(39, 'Can delete tbl_location', 10, 'delete_tbl_location'),
(40, 'Can view tbl_location', 10, 'view_tbl_location'),
(41, 'Can add tbl_login', 11, 'add_tbl_login'),
(42, 'Can change tbl_login', 11, 'change_tbl_login'),
(43, 'Can delete tbl_login', 11, 'delete_tbl_login'),
(44, 'Can view tbl_login', 11, 'view_tbl_login'),
(45, 'Can add tbl_donor', 12, 'add_tbl_donor'),
(46, 'Can change tbl_donor', 12, 'change_tbl_donor'),
(47, 'Can delete tbl_donor', 12, 'delete_tbl_donor'),
(48, 'Can view tbl_donor', 12, 'view_tbl_donor'),
(49, 'Can add tbl_bloodcenter', 13, 'add_tbl_bloodcenter'),
(50, 'Can change tbl_bloodcenter', 13, 'change_tbl_bloodcenter'),
(51, 'Can delete tbl_bloodcenter', 13, 'delete_tbl_bloodcenter'),
(52, 'Can view tbl_bloodcenter', 13, 'view_tbl_bloodcenter'),
(53, 'Can add tbl_blood', 14, 'add_tbl_blood'),
(54, 'Can change tbl_blood', 14, 'change_tbl_blood'),
(55, 'Can delete tbl_blood', 14, 'delete_tbl_blood'),
(56, 'Can view tbl_blood', 14, 'view_tbl_blood'),
(57, 'Can add tbl_donorrequest', 15, 'add_tbl_donorrequest'),
(58, 'Can change tbl_donorrequest', 15, 'change_tbl_donorrequest'),
(59, 'Can delete tbl_donorrequest', 15, 'delete_tbl_donorrequest'),
(60, 'Can view tbl_donorrequest', 15, 'view_tbl_donorrequest'),
(61, 'Can add tbl_bloodrequest', 16, 'add_tbl_bloodrequest'),
(62, 'Can change tbl_bloodrequest', 16, 'change_tbl_bloodrequest'),
(63, 'Can delete tbl_bloodrequest', 16, 'delete_tbl_bloodrequest'),
(64, 'Can view tbl_bloodrequest', 16, 'view_tbl_bloodrequest');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

DROP TABLE IF EXISTS `auth_user`;
CREATE TABLE IF NOT EXISTS `auth_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

DROP TABLE IF EXISTS `auth_user_groups`;
CREATE TABLE IF NOT EXISTS `auth_user_groups` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_user_id_6a12ed8b` (`user_id`),
  KEY `auth_user_groups_group_id_97559544` (`group_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

DROP TABLE IF EXISTS `auth_user_user_permissions`;
CREATE TABLE IF NOT EXISTS `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permissions_user_id_a95ead1b` (`user_id`),
  KEY `auth_user_user_permissions_permission_id_1fbb5f2c` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `bloodbankapp_tbl_blood`
--

DROP TABLE IF EXISTS `bloodbankapp_tbl_blood`;
CREATE TABLE IF NOT EXISTS `bloodbankapp_tbl_blood` (
  `blood_id` int(11) NOT NULL AUTO_INCREMENT,
  `stock` int(11) NOT NULL,
  `bloodbank_id_id` int(11) NOT NULL,
  `bloodgrp_id_id` int(11) NOT NULL,
  PRIMARY KEY (`blood_id`),
  KEY `bloodbankapp_tbl_blood_bloodbank_id_id_f956b922` (`bloodbank_id_id`),
  KEY `bloodbankapp_tbl_blood_bloodgrp_id_id_033ae142` (`bloodgrp_id_id`)
) ENGINE=MyISAM AUTO_INCREMENT=7 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `bloodbankapp_tbl_blood`
--

INSERT INTO `bloodbankapp_tbl_blood` (`blood_id`, `stock`, `bloodbank_id_id`, `bloodgrp_id_id`) VALUES
(1, 3, 1, 1),
(2, 8, 1, 5),
(6, 3, 13, 4),
(5, 10, 6, 6);

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE IF NOT EXISTS `django_admin_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6` (`user_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE IF NOT EXISTS `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=MyISAM AUTO_INCREMENT=17 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(2, 'auth', 'permission'),
(3, 'auth', 'group'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(6, 'sessions', 'session'),
(7, 'adminapp', 'tbl_bloodgrp'),
(8, 'adminapp', 'tbl_componenet'),
(9, 'adminapp', 'tbl_district'),
(10, 'adminapp', 'tbl_location'),
(11, 'guestapp', 'tbl_login'),
(12, 'guestapp', 'tbl_donor'),
(13, 'guestapp', 'tbl_bloodcenter'),
(14, 'bloodbankapp', 'tbl_blood'),
(15, 'donorapp', 'tbl_donorrequest'),
(16, 'donorapp', 'tbl_bloodrequest');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=23 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2025-02-18 09:05:47.927010'),
(2, 'auth', '0001_initial', '2025-02-18 09:05:48.205867'),
(3, 'admin', '0001_initial', '2025-02-18 09:05:48.290123'),
(4, 'admin', '0002_logentry_remove_auto_add', '2025-02-18 09:05:48.303197'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2025-02-18 09:05:48.325060'),
(6, 'adminapp', '0001_initial', '2025-02-18 09:05:48.405260'),
(7, 'contenttypes', '0002_remove_content_type_name', '2025-02-18 09:05:48.469413'),
(8, 'auth', '0002_alter_permission_name_max_length', '2025-02-18 09:05:48.498093'),
(9, 'auth', '0003_alter_user_email_max_length', '2025-02-18 09:05:48.582504'),
(10, 'auth', '0004_alter_user_username_opts', '2025-02-18 09:05:48.606026'),
(11, 'auth', '0005_alter_user_last_login_null', '2025-02-18 09:05:48.647361'),
(12, 'auth', '0006_require_contenttypes_0002', '2025-02-18 09:05:48.666142'),
(13, 'auth', '0007_alter_validators_add_error_messages', '2025-02-18 09:05:48.701200'),
(14, 'auth', '0008_alter_user_username_max_length', '2025-02-18 09:05:48.739426'),
(15, 'auth', '0009_alter_user_last_name_max_length', '2025-02-18 09:05:48.773722'),
(16, 'auth', '0010_alter_group_name_max_length', '2025-02-18 09:05:48.806862'),
(17, 'auth', '0011_update_proxy_permissions', '2025-02-18 09:05:48.826279'),
(18, 'auth', '0012_alter_user_first_name_max_length', '2025-02-18 09:05:48.854852'),
(19, 'guestapp', '0001_initial', '2025-02-18 09:05:48.999712'),
(20, 'bloodbankapp', '0001_initial', '2025-02-18 09:05:49.083576'),
(21, 'donorapp', '0001_initial', '2025-02-18 09:05:49.280428'),
(22, 'sessions', '0001_initial', '2025-02-18 09:05:49.320064');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
CREATE TABLE IF NOT EXISTS `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('dpk9jxoyxpc1jwhubxss4as6ue52272y', 'eyJsb2dpbklkIjoyfQ:1tuToH:NawKzPxeHR6Y9wx9g5nirtOD9kkfe9LKBSYYqtEmaG4', '2025-04-01 10:04:33.216943');

-- --------------------------------------------------------

--
-- Table structure for table `donorapp_tbl_bloodrequest`
--

DROP TABLE IF EXISTS `donorapp_tbl_bloodrequest`;
CREATE TABLE IF NOT EXISTS `donorapp_tbl_bloodrequest` (
  `request_id` int(11) NOT NULL AUTO_INCREMENT,
  `requestdate` date NOT NULL,
  `requireddate` date NOT NULL,
  `requiredunit` int(11) NOT NULL,
  `purpose` varchar(100) NOT NULL,
  `status` varchar(25) NOT NULL,
  `remark` varchar(100) NOT NULL,
  `bloodgrpid_id` int(11) NOT NULL,
  `componentid_id` int(11) NOT NULL,
  `donor_id` int(11) NOT NULL,
  PRIMARY KEY (`request_id`),
  KEY `donorapp_tbl_bloodrequest_bloodgrpid_id_1222d541` (`bloodgrpid_id`),
  KEY `donorapp_tbl_bloodrequest_componentid_id_98bfba25` (`componentid_id`),
  KEY `donorapp_tbl_bloodrequest_donor_id_12894abd` (`donor_id`)
) ENGINE=MyISAM AUTO_INCREMENT=12 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `donorapp_tbl_bloodrequest`
--

INSERT INTO `donorapp_tbl_bloodrequest` (`request_id`, `requestdate`, `requireddate`, `requiredunit`, `purpose`, `status`, `remark`, `bloodgrpid_id`, `componentid_id`, `donor_id`) VALUES
(1, '2025-02-19', '2025-02-24', 3, 'for surgeory', 'Accepted', 'NULL', 1, 1, 1),
(2, '2025-03-12', '2025-03-15', 1, 'Surheory', 'Rejected', 'We are sorry, the stock you ask would not be available.', 2, 2, 1),
(3, '2025-03-12', '2025-03-17', 1, 'surgoery', 'Rejected', 'We are sorry, the stock you ask would not be available.', 2, 2, 2),
(4, '2025-03-12', '2025-03-16', 2, 'accident case ', 'Accepted', 'NULL', 1, 2, 2),
(5, '2025-03-17', '2025-03-19', 2, 'for accident case\r\n', 'Accepted', 'NULL', 1, 2, 1),
(9, '2025-03-18', '2025-03-26', 2, 'emergency icu', 'Accepted', 'NULL', 6, 2, 3),
(8, '2025-03-18', '2025-03-24', 5, 'accident case emergency', 'Accepted', 'NULL', 6, 2, 6),
(10, '2025-03-18', '2025-03-26', 1, 'Emergency operation\r\n', 'Requested', 'NULL', 6, 2, 5),
(11, '2025-03-18', '2025-04-16', 2, 'emergency operation in icu', 'Requested', 'NULL', 6, 2, 3);

-- --------------------------------------------------------

--
-- Table structure for table `donorapp_tbl_donorrequest`
--

DROP TABLE IF EXISTS `donorapp_tbl_donorrequest`;
CREATE TABLE IF NOT EXISTS `donorapp_tbl_donorrequest` (
  `drequest_id` int(11) NOT NULL AUTO_INCREMENT,
  `requestdate` date NOT NULL,
  `donatedunit` int(11) NOT NULL,
  `donateddate` date DEFAULT NULL,
  `status` varchar(25) NOT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `bloodbank_id` int(11) NOT NULL,
  `bloodgrp_id` int(11) NOT NULL,
  `donor_id` int(11) NOT NULL,
  PRIMARY KEY (`drequest_id`),
  KEY `donorapp_tbl_donorrequest_bloodbank_id_68a94e3a` (`bloodbank_id`),
  KEY `donorapp_tbl_donorrequest_bloodgrp_id_c9dc0022` (`bloodgrp_id`),
  KEY `donorapp_tbl_donorrequest_donor_id_896f0976` (`donor_id`)
) ENGINE=MyISAM AUTO_INCREMENT=6 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `donorapp_tbl_donorrequest`
--

INSERT INTO `donorapp_tbl_donorrequest` (`drequest_id`, `requestdate`, `donatedunit`, `donateddate`, `status`, `remark`, `bloodbank_id`, `bloodgrp_id`, `donor_id`) VALUES
(1, '2025-02-19', 1, '2025-04-04', 'Accepted', 'thank you for your kindness\r\n', 2, 1, 1),
(3, '2025-03-12', 1, '2025-03-30', 'Accepted', 'Thank you', 2, 3, 2),
(5, '2025-03-18', 1, NULL, 'Requested', NULL, 13, 5, 3);

-- --------------------------------------------------------

--
-- Table structure for table `guestapp_tbl_bloodcenter`
--

DROP TABLE IF EXISTS `guestapp_tbl_bloodcenter`;
CREATE TABLE IF NOT EXISTS `guestapp_tbl_bloodcenter` (
  `bloodbank_id` int(11) NOT NULL AUTO_INCREMENT,
  `bloodbankname` varchar(25) NOT NULL,
  `phone` bigint(20) NOT NULL,
  `email` varchar(25) NOT NULL,
  `file` varchar(100) NOT NULL,
  `location_id` int(11) NOT NULL,
  `login_id` int(11) NOT NULL,
  PRIMARY KEY (`bloodbank_id`),
  KEY `guestapp_tbl_bloodcenter_location_id_86228021` (`location_id`),
  KEY `guestapp_tbl_bloodcenter_login_id_46e6ad89` (`login_id`)
) ENGINE=MyISAM AUTO_INCREMENT=15 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `guestapp_tbl_bloodcenter`
--

INSERT INTO `guestapp_tbl_bloodcenter` (`bloodbank_id`, `bloodbankname`, `phone`, `email`, `file`, `location_id`, `login_id`) VALUES
(1, 'bloodcenter13', 8976543210, 'emileldho3676@gmail.com', 'Screenshot_2025-02-18_154302.png', 2, 2),
(2, 'bloodcenter01', 8765565643, 'bloodcenter01@gmail.com', 'Screenshot_2025-02-18_154302_ytvBHAI.png', 3, 5),
(3, 'bloodcenter02', 9074013676, 'emileldho3676@gmail.com', 'Screenshot_2025-02-18_154302_r0eRybx.png', 2, 6),
(4, 'bloodbank01', 6756560911, 'bloodcenter01@gmail.com', 'Screenshot_2025-02-18_154302_ZCzJEtZ.png', 4, 7),
(5, 'bloodcenter12', 9847796898, 'adwaithraju4@gmail.com', 'Screenshot_2025-02-18_154302_p1iOW3m.png', 1, 8),
(6, 'bloodcenter20', 9092889234, 'adwaithraju4@gmail.com', 'Screenshot_2025-02-18_154302_qfpMRPE.png', 3, 10),
(12, 'bloodcenter100', 7676576500, 'adwaithraju4@gmail.com', 'Screenshot_2025-02-18_154302_EGejnyq.png', 3, 18),
(13, 'bloodcenter100', 7676576500, 'adwaithraju4@gmail.com', 'Screenshot_2025-02-18_154302_rf5mda7.png', 3, 19),
(14, 'bloodcenter200', 7676576500, 'adwaithraju4@gmail.com', 'Screenshot_2025-02-18_154302_36FHptN.png', 1, 22);

-- --------------------------------------------------------

--
-- Table structure for table `guestapp_tbl_donor`
--

DROP TABLE IF EXISTS `guestapp_tbl_donor`;
CREATE TABLE IF NOT EXISTS `guestapp_tbl_donor` (
  `donor_id` int(11) NOT NULL AUTO_INCREMENT,
  `donorname` varchar(25) NOT NULL,
  `phone` bigint(20) NOT NULL,
  `email` varchar(25) NOT NULL,
  `gender` varchar(25) NOT NULL,
  `date_of_birth` date NOT NULL,
  `idproof` varchar(100) NOT NULL,
  `lastdonationdate` date NOT NULL,
  `location_id` int(11) NOT NULL,
  `login_id` int(11) NOT NULL,
  PRIMARY KEY (`donor_id`),
  KEY `guestapp_tbl_donor_location_id_8e39af2d` (`location_id`),
  KEY `guestapp_tbl_donor_login_id_1d6192e8` (`login_id`)
) ENGINE=MyISAM AUTO_INCREMENT=7 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `guestapp_tbl_donor`
--

INSERT INTO `guestapp_tbl_donor` (`donor_id`, `donorname`, `phone`, `email`, `gender`, `date_of_birth`, `idproof`, `lastdonationdate`, `location_id`, `login_id`) VALUES
(1, 'Emil', 9304949292, 'emileldho3676@gmail.com', 'male', '2004-06-09', 'profile2_xuwAS3R.png', '2024-12-09', 3, 4),
(2, 'Anurag', 9868698000, 'adwaithraju4@gmail.com', 'male', '2003-10-23', 'shivan.png', '2025-01-06', 3, 9),
(3, 'Alan', 9868698000, 'adwaithraju4@gmail.com', 'male', '2004-06-17', 'WhatsApp_Image_2025-01-22_at_15.49.43.jpeg', '2024-08-26', 4, 11),
(4, 'Anand', 8686876097, 'adwaithraju4@gmail.com', 'male', '2004-06-18', 'profile2_0gyq9Jq.png', '2024-10-18', 3, 16),
(5, 'Chris', 7957859941, 'chrisjomo2020@gmail.com', 'male', '2004-07-18', 'profile2_q4GyFgh.png', '2025-01-09', 3, 20),
(6, 'Adwaith', 7907500165, 'adwaithraju4@gmail.com', 'male', '2003-11-23', 'Adwaith.jpeg', '2025-03-11', 1, 21);

-- --------------------------------------------------------

--
-- Table structure for table `guestapp_tbl_login`
--

DROP TABLE IF EXISTS `guestapp_tbl_login`;
CREATE TABLE IF NOT EXISTS `guestapp_tbl_login` (
  `loginid` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(25) NOT NULL,
  `password` varchar(25) NOT NULL,
  `role` varchar(25) NOT NULL,
  `status` varchar(25) NOT NULL,
  PRIMARY KEY (`loginid`)
) ENGINE=MyISAM AUTO_INCREMENT=23 DEFAULT CHARSET=latin1;

--
-- Dumping data for table `guestapp_tbl_login`
--

INSERT INTO `guestapp_tbl_login` (`loginid`, `username`, `password`, `role`, `status`) VALUES
(1, 'admin', 'admin', 'admin', 'admin'),
(2, 'blood1234', 'blood1', 'bloodbank', 'Accepted'),
(4, 'emil', '1234', 'donor', ''),
(5, 'blood01', '1111', 'bloodbank', 'Accepted'),
(6, 'blood2', '1122', 'bloodbank', 'Accepted'),
(7, 'blood12', '1000', 'bloodbank', 'Accepted'),
(8, 'blood03', '2311', 'bloodbank', 'Accepted'),
(9, 'anurag', '200210', 'donor', ''),
(10, 'blood2020', '2020', 'bloodbank', 'Accepted'),
(11, 'alan', '2100', 'donor', ''),
(19, 'blood100', '100100', 'bloodbank', 'Accepted'),
(20, 'chris', '0000', 'donor', ''),
(21, 'adwaith', '111111', 'donor', ''),
(16, 'anand', '5000', 'donor', ''),
(22, 'blood200', '200200', 'bloodbank', 'Accepted');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
