-- MySQL dump 10.13  Distrib 8.0.34, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: periods
-- ------------------------------------------------------
-- Server version	8.0.35

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `period`
--

DROP TABLE IF EXISTS `period`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `period` (
  `Period_date` date DEFAULT NULL,
  `Pain` varchar(20) DEFAULT NULL,
  `Bleeding_type` varchar(20) DEFAULT NULL,
  `Mood` varchar(20) DEFAULT NULL,
  `Craving` varchar(20) DEFAULT NULL,
  `Temperature` varchar(20) DEFAULT NULL,
  `Notes` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `period`
--

LOCK TABLES `period` WRITE;
/*!40000 ALTER TABLE `period` DISABLE KEYS */;
INSERT INTO `period` VALUES ('2025-02-04','Cramps','Heavy','sad','Chocolate','Normal','First day, heavy cramps'),('2025-02-05','Back Pain','Medium','Tired','Salty','Hot','Feeling sluggish'),('2025-02-06','Headache','Light','Fine','Sweet','Cold','Less bleeding today'),('2025-02-07','Ovulation','Spotting','Fine','Spicy','Normal','Almost done'),('2025-02-08','None','Spotting','Angry','Sweet','Normal','Minimal symptoms'),('2025-02-09','None','None','Tired','Salty','Normal','Period over!'),('2025-03-05','Cramps','Heavy','Angry','Chocolate','Hot','First day struggles'),('2025-03-07','Cramps','Light','Fine','Sweet','Cold','Flow reducing'),('2025-03-08','None','Spotting','Stressed','Spicy','Normal','End approaching'),('2025-03-09','Backache','Spotting','Fine','Sweet','Normal','Period almost done'),('2025-03-10','None','Spotting','Tired','Sweet','Normal','Period over!'),('2025-04-07','Cramps','Heavy','Tired','Sweet','Hot','Worst day of cycle'),('2025-04-08','Backache','Heavy','Angry','Salty','Cold','Low energy today'),('2025-04-09','ovulation','Light','Fine','Sweet','Normal','Bleeding reducing'),('2025-04-10','Headache','Spotting','Fine','Spicy','Normal','Almost done'),('2025-04-11','None','Spotting','Sad','Sweet','Normal','Period ending soon'),('2025-04-12','None','None','Happy','Sweet','Normal','Period over!');
/*!40000 ALTER TABLE `period` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-11-07 11:28:08
