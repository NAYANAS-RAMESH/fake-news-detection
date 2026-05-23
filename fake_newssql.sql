/*
SQLyog Community v13.3.0 (64 bit)
MySQL - 5.6.12-log : Database - fakenews
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`fakenews` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `fakenews`;

/*Table structure for table `auth_group` */

DROP TABLE IF EXISTS `auth_group`;

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_group` */

/*Table structure for table `auth_group_permissions` */

DROP TABLE IF EXISTS `auth_group_permissions`;

CREATE TABLE `auth_group_permissions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_group_permissions` */

/*Table structure for table `auth_permission` */

DROP TABLE IF EXISTS `auth_permission`;

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=61 DEFAULT CHARSET=latin1;

/*Data for the table `auth_permission` */

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values 
(1,'Can add log entry',1,'add_logentry'),
(2,'Can change log entry',1,'change_logentry'),
(3,'Can delete log entry',1,'delete_logentry'),
(4,'Can view log entry',1,'view_logentry'),
(5,'Can add permission',2,'add_permission'),
(6,'Can change permission',2,'change_permission'),
(7,'Can delete permission',2,'delete_permission'),
(8,'Can view permission',2,'view_permission'),
(9,'Can add group',3,'add_group'),
(10,'Can change group',3,'change_group'),
(11,'Can delete group',3,'delete_group'),
(12,'Can view group',3,'view_group'),
(13,'Can add user',4,'add_user'),
(14,'Can change user',4,'change_user'),
(15,'Can delete user',4,'delete_user'),
(16,'Can view user',4,'view_user'),
(17,'Can add content type',5,'add_contenttype'),
(18,'Can change content type',5,'change_contenttype'),
(19,'Can delete content type',5,'delete_contenttype'),
(20,'Can view content type',5,'view_contenttype'),
(21,'Can add session',6,'add_session'),
(22,'Can change session',6,'change_session'),
(23,'Can delete session',6,'delete_session'),
(24,'Can view session',6,'view_session'),
(25,'Can add article',7,'add_article'),
(26,'Can change article',7,'change_article'),
(27,'Can delete article',7,'delete_article'),
(28,'Can view article',7,'view_article'),
(29,'Can add login',8,'add_login'),
(30,'Can change login',8,'change_login'),
(31,'Can delete login',8,'delete_login'),
(32,'Can view login',8,'view_login'),
(33,'Can add user',9,'add_user'),
(34,'Can change user',9,'change_user'),
(35,'Can delete user',9,'delete_user'),
(36,'Can view user',9,'view_user'),
(37,'Can add staff',10,'add_staff'),
(38,'Can change staff',10,'change_staff'),
(39,'Can delete staff',10,'delete_staff'),
(40,'Can view staff',10,'view_staff'),
(41,'Can add report',11,'add_report'),
(42,'Can change report',11,'change_report'),
(43,'Can delete report',11,'delete_report'),
(44,'Can view report',11,'view_report'),
(45,'Can add notification',12,'add_notification'),
(46,'Can change notification',12,'change_notification'),
(47,'Can delete notification',12,'delete_notification'),
(48,'Can view notification',12,'view_notification'),
(49,'Can add news',13,'add_news'),
(50,'Can change news',13,'change_news'),
(51,'Can delete news',13,'delete_news'),
(52,'Can view news',13,'view_news'),
(53,'Can add complaint',14,'add_complaint'),
(54,'Can change complaint',14,'change_complaint'),
(55,'Can delete complaint',14,'delete_complaint'),
(56,'Can view complaint',14,'view_complaint'),
(57,'Can add detection',15,'add_detection'),
(58,'Can change detection',15,'change_detection'),
(59,'Can delete detection',15,'delete_detection'),
(60,'Can view detection',15,'view_detection');

/*Table structure for table `auth_user` */

DROP TABLE IF EXISTS `auth_user`;

CREATE TABLE `auth_user` (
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
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_user` */

/*Table structure for table `auth_user_groups` */

DROP TABLE IF EXISTS `auth_user_groups`;

CREATE TABLE `auth_user_groups` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_user_groups` */

/*Table structure for table `auth_user_user_permissions` */

DROP TABLE IF EXISTS `auth_user_user_permissions`;

CREATE TABLE `auth_user_user_permissions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_user_user_permissions` */

/*Table structure for table `django_admin_log` */

DROP TABLE IF EXISTS `django_admin_log`;

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `django_admin_log` */

/*Table structure for table `django_content_type` */

DROP TABLE IF EXISTS `django_content_type`;

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=latin1;

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values 
(1,'admin','logentry'),
(3,'auth','group'),
(2,'auth','permission'),
(4,'auth','user'),
(5,'contenttypes','contenttype'),
(7,'myapp','article'),
(14,'myapp','complaint'),
(15,'myapp','detection'),
(8,'myapp','login'),
(13,'myapp','news'),
(12,'myapp','notification'),
(11,'myapp','report'),
(10,'myapp','staff'),
(9,'myapp','user'),
(6,'sessions','session');

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=23 DEFAULT CHARSET=latin1;

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values 
(1,'contenttypes','0001_initial','2025-03-20 11:33:58.747124'),
(2,'auth','0001_initial','2025-03-20 11:33:59.574954'),
(3,'admin','0001_initial','2025-03-20 11:33:59.770954'),
(4,'admin','0002_logentry_remove_auto_add','2025-03-20 11:33:59.797129'),
(5,'admin','0003_logentry_add_action_flag_choices','2025-03-20 11:33:59.819095'),
(6,'contenttypes','0002_remove_content_type_name','2025-03-20 11:33:59.960920'),
(7,'auth','0002_alter_permission_name_max_length','2025-03-20 11:34:00.042325'),
(8,'auth','0003_alter_user_email_max_length','2025-03-20 11:34:00.119320'),
(9,'auth','0004_alter_user_username_opts','2025-03-20 11:34:00.145325'),
(10,'auth','0005_alter_user_last_login_null','2025-03-20 11:34:00.216318'),
(11,'auth','0006_require_contenttypes_0002','2025-03-20 11:34:00.226321'),
(12,'auth','0007_alter_validators_add_error_messages','2025-03-20 11:34:00.253322'),
(13,'auth','0008_alter_user_username_max_length','2025-03-20 11:34:00.334320'),
(14,'auth','0009_alter_user_last_name_max_length','2025-03-20 11:34:00.414319'),
(15,'auth','0010_alter_group_name_max_length','2025-03-20 11:34:00.498324'),
(16,'auth','0011_update_proxy_permissions','2025-03-20 11:34:00.531321'),
(17,'auth','0012_alter_user_first_name_max_length','2025-03-20 11:34:00.611322'),
(18,'myapp','0001_initial','2025-03-20 11:34:01.608756'),
(19,'myapp','0002_news_place','2025-03-20 11:34:01.705756'),
(20,'myapp','0003_auto_20250203_1649','2025-03-20 11:34:01.914763'),
(21,'myapp','0004_auto_20250308_1326','2025-03-20 11:34:02.151759'),
(22,'sessions','0001_initial','2025-03-20 11:34:02.225755');

/*Table structure for table `django_session` */

DROP TABLE IF EXISTS `django_session`;

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `django_session` */

insert  into `django_session`(`session_key`,`session_data`,`expire_date`) values 
('78jkd4ad1509dujdxkyic6993c0633yx','eyJsaWQiOjF9:1tvu90:oOuj3DCSjDLT6xoX4O4g2XgeTVoBdwxdcn9bZl_Omow','2025-04-05 08:23:50.121063');

/*Table structure for table `myapp_article` */

DROP TABLE IF EXISTS `myapp_article`;

CREATE TABLE `myapp_article` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `news_description` varchar(100) NOT NULL,
  `NEWS_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_article_NEWS_id_28693d7f_fk_myapp_news_id` (`NEWS_id`),
  CONSTRAINT `myapp_article_NEWS_id_28693d7f_fk_myapp_news_id` FOREIGN KEY (`NEWS_id`) REFERENCES `myapp_news` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_article` */

insert  into `myapp_article`(`id`,`news_description`,`NEWS_id`) values 
(1,'article1',4),
(2,'article2',3),
(3,'article3',2),
(4,'article4',1);

/*Table structure for table `myapp_complaint` */

DROP TABLE IF EXISTS `myapp_complaint`;

CREATE TABLE `myapp_complaint` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `complaint` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  `reply` varchar(100) NOT NULL,
  `USER_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_complaint_USER_id_21ed0b20_fk_myapp_user_id` (`USER_id`),
  CONSTRAINT `myapp_complaint_USER_id_21ed0b20_fk_myapp_user_id` FOREIGN KEY (`USER_id`) REFERENCES `myapp_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `myapp_complaint` */

/*Table structure for table `myapp_detection` */

DROP TABLE IF EXISTS `myapp_detection`;

CREATE TABLE `myapp_detection` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `detection` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  `reply` varchar(100) NOT NULL,
  `USER_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_detection_USER_id_f7040f21_fk_myapp_user_id` (`USER_id`),
  CONSTRAINT `myapp_detection_USER_id_f7040f21_fk_myapp_user_id` FOREIGN KEY (`USER_id`) REFERENCES `myapp_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `myapp_detection` */

/*Table structure for table `myapp_login` */

DROP TABLE IF EXISTS `myapp_login`;

CREATE TABLE `myapp_login` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL,
  `type` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_login` */

insert  into `myapp_login`(`id`,`username`,`password`,`type`) values 
(1,'admin','1234','admin'),
(2,'vaishu@gmail.com','8010','staff'),
(3,'vaishu@gmail.com','4481','staff'),
(4,'anu@gmail.com','8390','staff'),
(5,'ashi@gmail.com','6536','staff'),
(6,'keerthanakumblat@gmail.com','1234','user');

/*Table structure for table `myapp_news` */

DROP TABLE IF EXISTS `myapp_news`;

CREATE TABLE `myapp_news` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `news_title` varchar(100) NOT NULL,
  `photo` varchar(100) NOT NULL,
  `date` date NOT NULL,
  `STAFF_id` int(11) NOT NULL,
  `latitude` varchar(50) NOT NULL,
  `longitude` varchar(50) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_news_STAFF_id_a51b2f69_fk_myapp_staff_id` (`STAFF_id`),
  CONSTRAINT `myapp_news_STAFF_id_a51b2f69_fk_myapp_staff_id` FOREIGN KEY (`STAFF_id`) REFERENCES `myapp_staff` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_news` */

insert  into `myapp_news`(`id`,`news_title`,`photo`,`date`,`STAFF_id`,`latitude`,`longitude`) values 
(1,'pattambi nercha ','/media/20250322-133441.jpg','2025-03-22',1,'10.770388','76.37706'),
(2,'rain in ponnani','/media/20250322-133748.jpg','2025-03-22',1,'10.770388','76.37706'),
(3,'rain in pattambi','/media/20250322-130443.jpg','2025-03-22',1,'10.770388','76.37706'),
(4,'heavy rain','/media/20250322-130507.jpg','2025-03-22',1,'10.770388','76.37706');

/*Table structure for table `myapp_notification` */

DROP TABLE IF EXISTS `myapp_notification`;

CREATE TABLE `myapp_notification` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `notification` varchar(100) NOT NULL,
  `date` date NOT NULL,
  `STAFF_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_notification_STAFF_id_92741e05_fk_myapp_staff_id` (`STAFF_id`),
  CONSTRAINT `myapp_notification_STAFF_id_92741e05_fk_myapp_staff_id` FOREIGN KEY (`STAFF_id`) REFERENCES `myapp_staff` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_notification` */

insert  into `myapp_notification`(`id`,`notification`,`date`,`STAFF_id`) values 
(1,'noti1','2025-03-22',1),
(2,'noti2','2025-03-22',1),
(3,'noti3','2025-03-22',1),
(4,'noti4','2025-03-22',1);

/*Table structure for table `myapp_report` */

DROP TABLE IF EXISTS `myapp_report`;

CREATE TABLE `myapp_report` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `reason` varchar(100) NOT NULL,
  `ARTICLE_id` int(11) NOT NULL,
  `USER_id` int(11) NOT NULL,
  `date` date NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_report_ARTICLE_id_eaee5e3e_fk_myapp_article_id` (`ARTICLE_id`),
  KEY `myapp_report_USER_id_549bae6e_fk_myapp_user_id` (`USER_id`),
  CONSTRAINT `myapp_report_ARTICLE_id_eaee5e3e_fk_myapp_article_id` FOREIGN KEY (`ARTICLE_id`) REFERENCES `myapp_article` (`id`),
  CONSTRAINT `myapp_report_USER_id_549bae6e_fk_myapp_user_id` FOREIGN KEY (`USER_id`) REFERENCES `myapp_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `myapp_report` */

/*Table structure for table `myapp_staff` */

DROP TABLE IF EXISTS `myapp_staff`;

CREATE TABLE `myapp_staff` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `staff_name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone_number` bigint(20) NOT NULL,
  `photo` varchar(100) NOT NULL,
  `id_proof` varchar(100) NOT NULL,
  `pin` varchar(100) NOT NULL,
  `post` varchar(100) NOT NULL,
  `place` varchar(100) NOT NULL,
  `district` varchar(100) NOT NULL,
  `gender` varchar(100) NOT NULL,
  `LOGIN_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_staff_LOGIN_id_73bde0f5_fk_myapp_login_id` (`LOGIN_id`),
  CONSTRAINT `myapp_staff_LOGIN_id_73bde0f5_fk_myapp_login_id` FOREIGN KEY (`LOGIN_id`) REFERENCES `myapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_staff` */

insert  into `myapp_staff`(`id`,`staff_name`,`email`,`phone_number`,`photo`,`id_proof`,`pin`,`post`,`place`,`district`,`gender`,`LOGIN_id`) values 
(1,'asdfghj','vaishu@gmail.com',9999999999,'/media/20250322135604-1.jpg','/media/20250322125252.jpg','679999','edapl','edapl','malpr','Male',2),
(2,'asdfghj','vaishu@gmail.com',9999999999,'/media/20250322135439.jpg','/media/20250322135439.jpg','679999','edapl','edapl','malpr','Male',3),
(3,'anitha','anu@gmail.com',9999999999,'/media/20250322135700.jpg','/media/20250322135700.jpg','679999','edapl','edapl','malpr','Female',4),
(4,'ashifa','ashi@gmail.com',9999999999,'/media/20250322135909.jpg','/media/20250322135909.jpg','679999','edapl','edapl','malpr','Female',5);

/*Table structure for table `myapp_user` */

DROP TABLE IF EXISTS `myapp_user`;

CREATE TABLE `myapp_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_name` varchar(100) NOT NULL,
  `phone_number` bigint(20) NOT NULL,
  `email` varchar(100) NOT NULL,
  `photo` varchar(100) NOT NULL,
  `place` varchar(100) NOT NULL,
  `pin` varchar(100) NOT NULL,
  `post` varchar(100) NOT NULL,
  `district` varchar(100) NOT NULL,
  `gender` varchar(100) NOT NULL,
  `LOGIN_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_user_LOGIN_id_da832ded_fk_myapp_login_id` (`LOGIN_id`),
  CONSTRAINT `myapp_user_LOGIN_id_da832ded_fk_myapp_login_id` FOREIGN KEY (`LOGIN_id`) REFERENCES `myapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_user` */

insert  into `myapp_user`(`id`,`user_name`,`phone_number`,`email`,`photo`,`place`,`pin`,`post`,`district`,`gender`,`LOGIN_id`) values 
(1,'keerthana',9696969696,'keerthanakumblat@gmail.com','/media/user/20250322-1408S.jpg','ponnani ','679302','ponnani','malappuram ','Other',6);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
